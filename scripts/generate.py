"""Builds krows/_routes.py and krows/__init__.pyi from openapi.json, so the library and its types always say the same as the API."""
import json
import os
import re

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
spec = json.load(open(os.path.join(HERE, "openapi.json"), encoding="utf-8"))
GROUPS = {"team", "test_helpers", "checkout"}
SINGLE = {"/account", "/round", "/team/performance", "/team/surveys", "/team/trainings", "/team/metrics", "/team/reports"}


def snake(s):
    return s.replace("-", "_")


def name(method, path):
    """Path and method to resource and function: /invoices/{id}/issue is invoices.issue(id)"""
    parts = [p for p in path.split("/") if p]
    depth = 2 if parts[0] in GROUPS and (len(parts) > 2 or parts[0] != "test_helpers") else 1
    resource, rest = ".".join(map(snake, parts[:depth])), parts[depth:]
    if not rest:
        return resource, {"get": "get" if path in SINGLE else "list", "post": "create", "delete": "delete"}[method]
    if rest[-1].startswith("{"):
        return resource, {"get": "get", "patch": "update", "delete": "delete"}[method]
    if rest[-1] == "stock" and method == "post":
        return resource, "adjust_stock"
    return resource, snake(rest[-1])


routes = []
for path, ops in spec["paths"].items():
    for method, op in ops.items():
        resource, fn = name(method, path)
        content = op.get("requestBody", {}).get("content", {})
        reply = next((list(r.get("content", {}).values()) for k, r in op["responses"].items() if k[0] == "2"), [])
        binary = bool(reply) and reply[0].get("schema", {}).get("format") == "binary"
        flags = ("b" if binary else "") + ("u" if "multipart/form-data" in content else "") + ("l" if fn == "list" else "")
        routes.append((resource, fn, method.upper(), path, flags, op, content.get("application/json", {}).get("schema", {})))
assert len({(r[0], r[1]) for r in routes}) == len(routes), "repeated function"

HEAD = "# Generated from openapi.json by scripts/generate.py. Do not edit.\n"
with open(os.path.join(HERE, "krows", "_routes.py"), "w", encoding="utf-8") as f:
    f.write(HEAD + "# (resource, function, HTTP method, path, flags): l = list, b = returns a file, u = accepts a file\n")
    f.write(f'API_VERSION = "{spec["info"]["version"]}"\nROUTES = [\n')
    f.writelines(f'    ("{a}", "{b}", "{c}", "{d}", "{e}"),\n' for a, b, c, d, e, _, _ in routes)
    f.write("]\n")

PY = {"string": "str", "number": "float", "integer": "int", "boolean": "bool", "null": "None", "object": "Dict[str, Any]"}


def kind(s):
    if s.get("enum"):
        return "Optional[str]" if None in s["enum"] else "str"
    ts = s.get("type", "string")
    ts = ts if isinstance(ts, list) else [ts]
    main = next((t for t in ts if t != "null"), "string")
    if s.get("format") == "date":
        return "Union[str, date, None]" if "null" in ts else "Union[str, date]"
    x = ("List[" + ("Dict[str, Any]" if s.get("items", {}).get("type") == "object" else "str") + "]") if main == "array" else PY[main]
    return f"Optional[{x}]" if "null" in ts else x


def title(s):
    return "".join(x.capitalize() for x in re.split(r"[._]", s))


tree = {}
for resource, fn, method, path, flags, op, body in routes:
    args = ["self"] + [f"{x}: str" for x in re.findall(r"\{(\w+)\}", path)]
    fields = [(k, kind(v), k in body.get("required", []) and "u" not in flags) for k, v in body.get("properties", {}).items()]
    fields += [(p["name"], kind(p["schema"]), False) for p in op["parameters"] if p.get("in") == "query"]
    if "u" in flags:
        fields = [("file", "Union[str, bytes, IO[bytes]]", False), ("filename", "Optional[str]", False)] + fields
    if fields or flags or method != "GET":
        args.append("*")
    args += [f"{k}: {t}" if need else f"{k}: {t} = ..." for k, t, need in sorted(fields, key=lambda x: not x[2]) if k.isidentifier() and k not in ("from",)]
    if not body.get("properties") and method in ("POST", "PATCH") or any(k == "from" for k, _, _ in fields):
        args.append("**params: Any")
    if method != "GET":
        args.insert(args.index("*") + 1, "idempotency_key: Optional[str] = ...")
    if "l" in flags and not fields:
        args += ["limit: int = ...", "starting_after: str = ..."]
    if args[-1] == "*":
        args.pop()
    back = "bytes" if "b" in flags else "Pages" if "l" in flags else "Object"
    doc = ". ".join(x.rstrip(".") for x in (op.get("summary"), op.get("description")) if x) + "."
    tree.setdefault(resource, []).append(f"    def {fn}({', '.join(args)}) -> {back}:\n        \"\"\"{doc}\"\"\"\n")

with open(os.path.join(HERE, "krows", "__init__.pyi"), "w", encoding="utf-8") as f:
    f.write(HEAD + open(os.path.join(HERE, "scripts", "types.pyi"), encoding="utf-8").read() + "\n")
    groups = {}
    for r in sorted(tree, key=lambda x: "." not in x):
        a, _, b = r.partition(".")
        if b:
            groups.setdefault(a, []).append(b)
        f.write(f"class {title(r)}:\n")
        f.writelines(f"    {b}: {title(r + '.' + b)}\n" for b in groups.get(r, []) if not _)
        f.write("\n".join(tree[r]) + "\n\n")
    for g, bs in groups.items():
        if g not in tree:
            f.write(f"class {title(g)}:\n" + "".join(f"    {b}: {title(g + '.' + b)}\n" for b in bs) + "\n\n")
    f.write("class Krows:\n    webhooks: Webhooks\n")
    for a in dict.fromkeys(r.split(".")[0] for r in (x[0] for x in routes)):
        f.write(f"    {a}: {title(a)}\n")
    f.write('''
    def __init__(self, key: Optional[str] = ..., *, base_url: Optional[str] = ..., timeout: float = ..., max_retries: int = ..., account: Optional[str] = ...) -> None:
        """Without a key it uses the KROWS_KEY environment variable. With a developer key, account is the company every request is for."""

    def with_account(self, account: str) -> "Krows":
        """The same key acting for one of your accounts. Only for developer keys: https://developers.krows.app/platform/"""

    def request(self, method: str, path: str, params: Optional[Dict[str, Any]] = ..., *, idempotency_key: Optional[str] = ...) -> Object:
        """Any route, including ones newer than this version of the library."""
''')
print(len(routes), "functions")
