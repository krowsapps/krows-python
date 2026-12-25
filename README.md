# krows

The official [Krows](https://krows.app) library for Python. Customers, invoices, payments, stock, expenses and team.

```bash
pip install krows
```

It has no dependencies and needs Python 3.9 or later. Create a key in [Developers](https://app.krows.app/?devs=api). Test keys, which start with `sk_test_`, work on sample data that only you see.

```python
from krows import Krows

krows = Krows()  # reads the KROWS_KEY environment variable

invoice = krows.invoices.create(
    customer="cus_01000000000040008000000000000001",
    lines=[{"description": "Consulting", "quantity": 6, "unit_price": 60}],
    issue=True,
)
print(invoice.number, invoice.total)
```

Every route of the [API](https://developers.krows.app/api/) has its function, with types for your editor. IDs go first and the fields by name:

```python
krows.customers.get("cus_…")
krows.invoices.mark_paid("inv_…", method="bank_transfer")
krows.team.people.list()
krows.request("GET", "/invoices", {"limit": 5})  # or any route by hand
```

**Lists.** `for` goes through every page. `.data` has only the first one.

```python
for invoice in krows.invoices.list(status="open"):
    print(invoice.number)
```

**Files.**

```python
krows.expenses.create(file="receipt.pdf")
open("invoice.pdf", "wb").write(krows.invoices.pdf("inv_…"))
```

**Errors.** They always say what to fix. `code` never changes, so use it in your program.

```python
from krows import KrowsError

try:
    krows.customers.create(name="Bar Pepe", external_id="crm-1042")
except KrowsError as e:
    if e.code != "external_id_taken":
        raise
    print("Already there:", e.existing)
```

**Retries.** A cut connection, a 429 or a 502 is tried again twice, always with the same `Idempotency-Key`, so nothing is done twice. Change it with `Krows(max_retries=0, timeout=10)`, or set your own key per request with `idempotency_key="order-1234"`.

**Many companies.** With a [developer key](https://developers.krows.app/platform/), one key works for all your customers.

```python
account = krows.accounts.create(name="Bar Pepe", tax_id="B87654323")
krows.with_account(account.id).invoices.list()
```

**Webhooks.** Pass the body exactly as it arrived.

```python
from krows import webhooks

event = webhooks.verify(request.data, request.headers.get("Krows-Signature"), os.environ["KROWS_WEBHOOK_SECRET"])
```

To get them on your own computer, use `krows listen` from the [command line](https://developers.krows.app/cli/).

## Working on it

`openapi.json` is the API. `python scripts/generate.py` turns it into the functions and the types, and `python -m unittest discover tests` checks them against a fake server.

Found something wrong? Open an issue, or write to hello@krows.app if it is about your account. Security problems go to hello@krows.app, never to an issue.
