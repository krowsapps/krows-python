"""Official Krows library: customers, invoices, payments, stock, expenses and team.

    from krows import Krows

    krows = Krows()  # uses the KROWS_KEY environment variable
    invoice = krows.invoices.create(customer="cus_…", lines=[{"description": "Consulting", "unit_price": 60}], issue=True)
    print(invoice.number, invoice.total)

No dependencies. Docs: https://developers.krows.app
"""
import datetime
import decimal
import hashlib
import hmac
import json
import os
import random
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

from ._routes import API_VERSION, ROUTES

__version__ = "1.1.0"
__all__ = ["Krows", "KrowsError", "Object", "Pages", "webhooks"]
_RETRY = {408, 425, 429, 502, 503, 504}


class KrowsError(Exception):
    def __init__(self, message, type="api_error", code="unknown", status=0, param=None, existing=None, doc_url=None, request_id=None):
        super().__init__(message)
        self.message, self.type, self.code, self.status = message, type, code, status
        self.param, self.existing, self.doc_url, self.request_id = param, existing, doc_url, request_id


class Object(dict):
    """What the API returns. Read it as a dictionary or with a dot: invoice["total"] or invoice.total"""

    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name) from None


class Pages:
    """A list. Go through it with for to get every object of every page, or read .data for the first page only"""

    def __init__(self, ask, params):
        self._ask, self._params, self._first = ask, params, ask(params)
        self.data, self.has_more = self._first["data"], self._first["has_more"]

    def __iter__(self):
        page = self._first
        while True:
            yield from page["data"]
            last = page["data"][-1].get("id") if page["data"] else None
            if not page["has_more"] or not last:
                return
            page = self._ask({**self._params, "starting_after": last})

    def __repr__(self):
        return f"<Pages {len(self.data)}{'+' if self.has_more else ''}>"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):  # the key never travels to another address
        return None


_open = urllib.request.build_opener(_NoRedirect).open


def _plain(x):
    if isinstance(x, (datetime.date, datetime.datetime)):
        return x.isoformat()[:10]
    if isinstance(x, decimal.Decimal):
        return float(x)
    raise TypeError(f"{type(x).__name__} can't be sent as JSON")


def _text(v):
    return "true" if v is True else "false" if v is False else v.isoformat()[:10] if isinstance(v, (datetime.date, datetime.datetime)) else str(v)


def _form(params):
    params = dict(params)
    file, name = params.pop("file"), params.pop("filename", None)
    if isinstance(file, (str, os.PathLike)):
        name = name or os.path.basename(file)
        with open(file, "rb") as f:
            file = f.read()
    elif hasattr(file, "read"):
        name, file = name or os.path.basename(str(getattr(file, "name", ""))), file.read()
    if not name:
        raise KrowsError("Say the name of the file in filename, like invoice.pdf.", "invalid_request_error", "parameter_missing", param="filename")
    mark = uuid.uuid4().hex
    name = name.replace("\\", "").replace('"', "%22").replace("\r", " ").replace("\n", " ")
    parts = [f'--{mark}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\nContent-Type: application/octet-stream\r\n\r\n'.encode() + file + b"\r\n"]
    for k, v in params.items():
        if v is not None:
            parts.append(f'--{mark}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{json.dumps(v) if isinstance(v, dict) else _text(v)}\r\n'.encode())
    return b"".join(parts) + f"--{mark}--\r\n".encode(), f"multipart/form-data; boundary={mark}"


class _Resource:
    def __init__(self, name):
        self._name = name

    def __repr__(self):
        return f"<krows.{self._name}>"


class Krows:
    def __init__(self, key=None, *, base_url=None, timeout=30, max_retries=2, account=None):
        key = key or os.environ.get("KROWS_KEY") or ""
        if not re.match(r"(sk|rk)_(test|live)_", key):
            raise KrowsError("Krows needs a secret key, which starts with sk_test_, sk_live_, rk_test_ or rk_live_. Create one at https://app.krows.app/?devs=api, or at https://developers.krows.app/console/ if it is for your customers", "authentication_error", "key_missing")
        self._key, self._base = key, (base_url or os.environ.get("KROWS_API") or "https://api.krows.app/v1").rstrip("/")
        self._timeout, self._retries, self._account, self.webhooks = timeout, max_retries, account or os.environ.get("KROWS_ACCOUNT"), webhooks
        for route in ROUTES:
            at = self
            for i, part in enumerate(route[0].split(".")):
                if not hasattr(at, part):
                    setattr(at, part, _Resource(".".join(route[0].split(".")[: i + 1])))
                at = getattr(at, part)
            setattr(at, route[1], self._function(*route))

    def __repr__(self):
        return f"<Krows {self._key[:8]}…{self._key[-4:]}>"

    def _function(self, resource, fn, method, path, flags):
        holes = re.findall(r"\{(\w+)\}", path)

        def call(*ids, idempotency_key=None, **params):
            if len(ids) != len(holes) or not all(isinstance(x, str) and x for x in ids):
                raise TypeError(f"{resource}.{fn} takes " + (f"{', '.join(holes)} first and the fields by name" if holes else "its fields by name, like name='Bar Pepe'"))
            p = path
            for hole, value in zip(holes, ids):
                p = p.replace("{%s}" % hole, urllib.parse.quote(value, safe=""))
            if "l" in flags:
                return Pages(lambda q: self._send("GET", p, q), params)
            return self._send(method, p, params, idempotency_key, "b" in flags)

        call.__name__, call.__qualname__, call.__doc__ = fn, f"{resource}.{fn}", f"{method} /v1{path}"
        return call

    def with_account(self, account):
        """The same key acting for one of your accounts. Only for developer keys."""
        return Krows(self._key, base_url=self._base, timeout=self._timeout, max_retries=self._retries, account=account)

    def request(self, method, path, params=None, *, idempotency_key=None):
        """Any route, including ones newer than this version of the library."""
        return self._send(method.upper(), re.sub(r"^(/v1)?/?", "/", path, count=1), params or {}, idempotency_key)

    def _send(self, method, path, params, idempotency_key=None, binary=False):
        headers = {"Authorization": f"Bearer {self._key}", "Accept": "*/*" if binary else "application/json", "User-Agent": f"krows-python/{__version__}", "Krows-Client": f"krows-python/{__version__} api/{API_VERSION}"}
        if self._account:
            headers["Krows-Account"] = self._account
        url, body = self._base + path, None
        if method == "GET":
            q = {k: _text(v) for k, v in params.items() if v is not None}
            url += ("&" if "?" in url else "?") + urllib.parse.urlencode(q) if q else ""
        else:
            # The same key in every try: if the first one did arrive, it isn't done twice
            headers["Idempotency-Key"] = idempotency_key or str(uuid.uuid4())
            if params.get("file") is not None:
                body, headers["Content-Type"] = _form(params)
            elif params:
                body, headers["Content-Type"] = json.dumps(params, default=_plain).encode(), "application/json"
        n = 0
        while True:
            status, asked = 0, 0.0
            try:
                with _open(urllib.request.Request(url, body, headers, method=method), timeout=self._timeout) as r:
                    raw = r.read()
                    return raw if binary else json.loads(raw, object_hook=Object)
            except urllib.error.HTTPError as e:
                status, raw, rid = e.code, e.read(), e.headers.get("request-id")
                try:
                    asked = float(e.headers.get("retry-after") or 0)
                except ValueError:
                    pass
                problem = None
            except (OSError, ValueError) as e:  # no network, cut half way or too slow
                problem = e
            if n < self._retries and (problem is not None or status in _RETRY):
                time.sleep(min(asked, 60) if asked > 0 else min(0.5 * 2**n, 8) * random.uniform(0.75, 1.25))
                n += 1
                continue
            if problem is not None:
                late = isinstance(problem, TimeoutError) or isinstance(getattr(problem, "reason", None), TimeoutError)
                raise KrowsError(f"Krows did not answer in {self._timeout} seconds." if late else "Could not connect to Krows. Check your connection.", "connection_error", "timeout" if late else "connection_failed") from problem
            try:
                e = json.loads(raw)["error"]
            except (ValueError, KeyError, TypeError):
                e = {}
            raise KrowsError(e.get("message") or f"Krows answered {status}.", e.get("type", "api_error"), e.get("code", "unknown"), status, e.get("param"), e.get("existing"), e.get("doc_url"), rid)


class webhooks:
    @staticmethod
    def verify(body, signature, secret, tolerance=300):
        """Checks the Krows-Signature header and returns the event. Pass the body exactly as it arrived."""

        def bad(m):
            return KrowsError(m, "invalid_request_error", "signature_invalid")

        if not secret:
            raise bad("The secret of the endpoint is missing. It starts with whsec_.")
        parts = [x.strip().partition("=")[::2] for x in (signature or "").split(",")]
        t, v1 = next((v for k, v in parts if k == "t"), ""), [v for k, v in parts if k == "v1"]
        if not re.fullmatch(r"[0-9]+", t) or not v1:
            raise bad("The Krows-Signature header is missing or is not complete.")
        if abs(time.time() - int(t)) > tolerance:
            raise bad("The signature is too old. Check the clock of your server.")
        raw = body.encode() if isinstance(body, str) else bytes(body)
        good = hmac.new(secret.encode(), t.encode() + b"." + raw, hashlib.sha256).hexdigest()
        if not any(hmac.compare_digest(good.encode(), v.encode()) for v in v1):
            raise bad("The signature does not match. Pass the body exactly as it arrived and check the secret.")
        return json.loads(raw, object_hook=Object)
