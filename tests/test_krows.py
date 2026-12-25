import hashlib
import hmac
import json
import os
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from krows import Krows, KrowsError, webhooks  # noqa: E402

answers, seen = [], []


class Fake(BaseHTTPRequestHandler):
    """A fake API that answers what each test asks and remembers what it received"""

    def _any(self):
        body = self.rfile.read(int(self.headers.get("content-length") or 0))
        seen.append((self.command, self.path, dict(self.headers), body))
        status, reply = answers.pop(0) if answers else (200, {"ok": True})
        if status == 0:
            return self.connection.close()
        raw = reply if isinstance(reply, bytes) else json.dumps(reply).encode()
        self.send_response(status)
        self.send_header("content-length", str(len(raw)))
        self.send_header("request-id", "req_1")
        self.end_headers()
        self.wfile.write(raw)

    do_GET = do_POST = do_PATCH = do_DELETE = _any

    def log_message(self, *a):
        pass


server = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
threading.Thread(target=server.serve_forever, daemon=True).start()


def api(*a):
    answers[:], seen[:] = list(a), []
    return Krows("sk_test_abc", base_url=f"http://127.0.0.1:{server.server_port}/v1")


def sign(body, secret="whsec_x", t=None):
    t = str(t or int(time.time()))
    return f"t={t},v1={hmac.new(secret.encode(), t.encode() + b'.' + body, hashlib.sha256).hexdigest()}"


class Tests(unittest.TestCase):
    def test_sends_the_request(self):
        c = api((201, {"id": "cus_1", "metadata": {"a": 1}})).customers.create(name="Bar Pepe")
        self.assertEqual((c.id, c["id"], c.metadata.a), ("cus_1", "cus_1", 1))
        method, path, headers, body = seen[0]
        self.assertEqual((method, path, json.loads(body)), ("POST", "/v1/customers", {"name": "Bar Pepe"}))
        self.assertEqual(headers["Authorization"], "Bearer sk_test_abc")

    def test_names_follow_the_routes(self):
        k = api()
        k.invoices.mark_paid("inv_1", method="cash"), k.products.adjust_stock("prod_1", action="set", quantity=1), k.team.time_off.approve("off_1")
        k.test_helpers.payment_links.pay("plink_1"), k.test_helpers.reset(), k.checkout.sessions.create()
        self.assertEqual([f"{m} {p[3:]}" for m, p, _, _ in seen], ["POST /invoices/inv_1/mark_paid", "POST /products/prod_1/stock", "POST /team/time-off/off_1/approve", "POST /test_helpers/payment_links/plink_1/pay", "POST /test_helpers/reset", "POST /checkout/sessions"])

    def test_an_id_can_never_change_the_route(self):
        k = api()
        k.customers.get("../account?x=1")
        self.assertEqual(seen[0][1], "/v1/customers/..%2Faccount%3Fx%3D1")
        self.assertRaises(TypeError, k.customers.get)
        self.assertRaises(TypeError, k.customers.create, {"name": "x"})

    def test_goes_through_every_page(self):
        k = api((200, {"data": [{"id": "a"}, {"id": "b"}], "has_more": True}), (200, {"data": [{"id": "c"}], "has_more": False}))
        self.assertEqual([x.id for x in k.customers.list(limit=2)], ["a", "b", "c"])
        self.assertEqual(seen[1][1], "/v1/customers?limit=2&starting_after=b")

    def test_tries_again_with_the_same_key(self):
        self.assertEqual(api((502, b""), (0, None), (201, {"id": "inv_1"})).invoices.create(lines=[]).id, "inv_1")
        self.assertEqual((len(seen), len({h["Idempotency-Key"] for _, _, h, _ in seen})), (3, 1))

    def test_an_error_says_everything(self):
        with self.assertRaises(KrowsError) as r:
            api((400, {"error": {"type": "invalid_request_error", "code": "parameter_unknown", "message": "Unknown parameter: nmae.", "param": "nmae"}})).customers.create(nmae="x")
        e = r.exception
        self.assertEqual((e.code, e.param, e.status, e.request_id, len(seen)), ("parameter_unknown", "nmae", 400, "req_1", 1))

    def test_files(self):
        k = api((202, {"id": "exp_1"}), (200, b"%PDF"))
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "a.pdf")
            with open(path, "wb") as f:
                f.write(b"%PDF-1")
            k.expenses.create(file=path, metadata={"a": 1})
        self.assertIn(b'filename="a.pdf"', seen[0][3])
        self.assertIn(b'{"a": 1}', seen[0][3])
        self.assertEqual(k.invoices.pdf("inv_1"), b"%PDF")

    def test_one_key_for_many_accounts(self):
        k = api()
        k.accounts.create(name="Bar Pepe", tax_id="B87654323")
        k.with_account("acct_1").request("GET", "/invoices")
        k.request("GET", "/customers")
        self.assertEqual([next((v for h, v in x[2].items() if h.lower() == "krows-account"), None) for x in seen], [None, "acct_1", None])

    def test_keys(self):
        self.assertRaises(KrowsError, Krows, "pk_test_abc")
        self.assertNotIn("sk_test_abcdefghijkl", repr(Krows("sk_test_abcdefghijkl")))

    def test_signature(self):
        body = '{"id":"evt_1","n":"ñ"}'.encode()
        self.assertEqual(webhooks.verify(body, sign(body), "whsec_x").n, "ñ")
        for b, s, k in ((body + b" ", sign(body), "whsec_x"), (body, sign(body, "other"), "whsec_x"), (body, sign(body, t=1700000000), "whsec_x"), (body, None, "whsec_x"), (body, "t=1,v1=ñ", "whsec_x"), (body, sign(body), "")):
            with self.assertRaises(KrowsError) as r:
                webhooks.verify(b, s, k)
            self.assertEqual(r.exception.code, "signature_invalid")


if __name__ == "__main__":
    unittest.main()
