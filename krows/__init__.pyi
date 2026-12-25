# Generated from openapi.json by scripts/generate.py. Do not edit.
from datetime import date
from typing import IO, Any, Dict, Iterator, List, Optional, Union

__version__: str

class Object(Dict[str, Any]):
    """What the API returns. Read it as a dictionary or with a dot: invoice["total"] or invoice.total"""
    def __getattr__(self, name: str) -> Any: ...

class Pages:
    """A list. Go through it with for to get every object of every page, or read .data for the first page only"""
    data: List[Object]
    has_more: bool
    def __iter__(self) -> Iterator[Object]: ...

class KrowsError(Exception):
    message: str
    type: str
    code: str
    status: int
    param: Optional[str]
    existing: Optional[str]
    doc_url: Optional[str]
    request_id: Optional[str]

class Webhooks:
    @staticmethod
    def verify(body: Union[str, bytes], signature: Optional[str], secret: str, tolerance: int = ...) -> Object:
        """Checks the Krows-Signature header and returns the event. Raises KrowsError with code signature_invalid if it isn't from Krows. Pass the body exactly as it arrived."""

webhooks: Webhooks


class TestHelpersPaymentLinks:
    def pay(self, id: str, *, idempotency_key: Optional[str] = ..., quantity: int = ..., customer: str = ...) -> Object:
        """Pay a link. Does what a customer would: creates the payment, its invoice and, if it applies, the subscription."""


class TeamPeople:
    def list(self, *, status: str = ..., team_id: str = ..., email: str = ...) -> Pages:
        """List people."""

    def create(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Add someone."""

    def get(self, id: str) -> Object:
        """One person, with their time off."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Change their data."""

    def delete(self, id: str, *, idempotency_key: Optional[str] = ...) -> Object:
        """Delete someone added by mistake."""

    def offboard(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Start offboarding, with end_date and reason."""

    def reactivate(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Undo it."""

    def invite(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Invite them again."""

    def activate(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Finish their onboarding."""


class TeamTeams:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """List teams."""

    def create(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Create a team."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Change it."""

    def delete(self, id: str, *, idempotency_key: Optional[str] = ...) -> Object:
        """Delete it."""


class TeamTimeOff:
    def list(self, *, to: str = ..., person_id: str = ..., status: str = ..., **params: Any) -> Pages:
        """List time off."""

    def create(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Add time off, with person_id, type, from and to."""

    def balances(self) -> Object:
        """Days left for each person."""

    def approve(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Approve it."""

    def decline(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Decline it."""

    def cancel(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Cancel it."""


class TeamHolidays:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """Public and company holidays."""


class TeamClockIns:
    def list(self, *, to: str = ..., person_id: str = ..., **params: Any) -> Pages:
        """List clock-ins."""

    def create(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Add or correct one."""


class TeamShifts:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """List shifts between from and to."""

    def create(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Save several at once, in shifts."""

    def delete(self, *, idempotency_key: Optional[str] = ...) -> Object:
        """Delete those in ids."""

    def publish(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Publish them, and tell people with notify."""

    def copy(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Copy a week to another, with to_start."""


class TeamPayments:
    def list(self, *, status: str = ...) -> Pages:
        """Payments to people."""

    def create(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Create one, with person_id, type, description and amount."""

    def approve(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Approve it."""

    def decline(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Decline a payment."""

    def mark_paid(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Mark a payment as paid."""


class TeamPayroll:
    def get(self, month: str) -> Object:
        """Spanish payslips for a month, like 2027-01."""

    def close(self, month: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Close the month."""


class TeamJobs:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """List jobs."""

    def create(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Create a job."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Change a job."""


class TeamCandidates:
    def list(self, *, job_id: str = ...) -> Pages:
        """List candidates."""

    def create(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Add a candidate, for example from your careers page."""

    def move(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Move to another stage."""

    def hire(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Hire, and create the person."""


class TeamContracts:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """Contracts and whether they are signed."""


class TeamDocuments:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """Company documents and who signed them."""


class TeamTasks:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """Onboarding and offboarding tasks."""


class TeamPerformance:
    def get(self) -> Object:
        """Goals, reviews and meetings."""


class TeamSurveys:
    def get(self) -> Object:
        """Survey results, always anonymous."""


class TeamTrainings:
    def get(self) -> Object:
        """Training."""


class TeamReports:
    def get(self) -> Object:
        """Absence, turnover and overtime for a year."""


class TeamMetrics:
    def get(self) -> Object:
        """Team figures with no personal data, for investors."""


class CheckoutSessions:
    def create(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Create a session and send the investor to its url."""

    def get(self, id: str) -> Object:
        """open, complete or expired."""

    def expire(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Close it so it can no longer be paid."""


class Customers:
    def create(self, *, idempotency_key: Optional[str] = ..., name: str, type: str = ..., email: Optional[str] = ..., phone: Optional[str] = ..., tax_id: Optional[str] = ..., country: str = ..., address: Optional[str] = ..., currency: Optional[str] = ..., notes: Optional[str] = ..., tags: Optional[List[str]] = ..., marketing_consent: bool = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Create a customer."""

    def list(self, *, limit: int = ..., starting_after: str = ..., email: str = ..., tax_id: str = ..., type: str = ..., archived: bool = ..., external_id: str = ...) -> Pages:
        """List customers."""

    def get(self, id: str) -> Object:
        """Get a customer."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., name: str = ..., type: str = ..., email: Optional[str] = ..., phone: Optional[str] = ..., tax_id: Optional[str] = ..., country: str = ..., address: Optional[str] = ..., currency: Optional[str] = ..., notes: Optional[str] = ..., tags: Optional[List[str]] = ..., marketing_consent: bool = ..., archived: bool = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Change a customer. Only the fields you send change. Invoices already issued keep the old data."""


class Products:
    def create(self, *, idempotency_key: Optional[str] = ..., name: str, description: Optional[str] = ..., type: str = ..., price: float = ..., tax_rate: float = ..., sku: Optional[str] = ..., barcode: Optional[str] = ..., category: Optional[str] = ..., unit: str = ..., cost: Optional[float] = ..., url: Optional[str] = ..., sellable: bool = ..., track_stock: bool = ..., stock: float = ..., stock_minimum: Optional[float] = ..., supplier: Optional[str] = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Create a product."""

    def list(self, *, limit: int = ..., starting_after: str = ..., sku: str = ..., barcode: str = ..., type: str = ..., supplier: str = ..., archived: bool = ..., external_id: str = ...) -> Pages:
        """List products."""

    def get(self, id: str) -> Object:
        """Get a product."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., name: str = ..., description: Optional[str] = ..., type: str = ..., price: float = ..., tax_rate: float = ..., sku: Optional[str] = ..., barcode: Optional[str] = ..., category: Optional[str] = ..., unit: str = ..., cost: Optional[float] = ..., url: Optional[str] = ..., sellable: bool = ..., track_stock: bool = ..., stock_minimum: Optional[float] = ..., supplier: Optional[str] = ..., archived: bool = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Change a product. Only the fields you send change."""

    def stock(self, id: str) -> Object:
        """Get the stock. Total units and how many are in each warehouse."""

    def adjust_stock(self, id: str, *, idempotency_key: Optional[str] = ..., action: str, quantity: float, warehouse: Optional[str] = ..., note: Optional[str] = ...) -> Object:
        """Change the stock. If two changes arrive at once, both count. Turns on `track_stock` if it was off."""


class StockMovements:
    def list(self, *, limit: int = ..., starting_after: str = ..., product: str = ..., type: str = ...) -> Pages:
        """List movements."""

    def get(self, id: str) -> Object:
        """Get a movement."""


class Warehouses:
    def list(self, *, limit: int = ..., starting_after: str = ..., archived: bool = ...) -> Pages:
        """List warehouses."""

    def get(self, id: str) -> Object:
        """Get a warehouse."""


class Invoices:
    def create(self, *, idempotency_key: Optional[str] = ..., lines: List[Dict[str, Any]], customer: Optional[str] = ..., type: str = ..., currency: str = ..., due_date: Union[str, date, None] = ..., withholding_rate: float = ..., notes: Optional[str] = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ..., issue: bool = ..., send: bool = ...) -> Object:
        """Create an invoice. It is created as a draft. With `issue` and `send` you create it, issue it and email it in one go. If the email fails, the invoice is still issued and the answer includes `warnings`."""

    def list(self, *, limit: int = ..., starting_after: str = ..., status: str = ..., type: str = ..., customer: str = ..., number: str = ..., issued_from: Union[str, date] = ..., issued_to: Union[str, date] = ..., due_to: Union[str, date] = ..., external_id: str = ...) -> Pages:
        """List invoices."""

    def get(self, id: str) -> Object:
        """Get an invoice."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., customer: Optional[str] = ..., type: str = ..., lines: List[Dict[str, Any]] = ..., currency: str = ..., due_date: Union[str, date, None] = ..., withholding_rate: float = ..., notes: Optional[str] = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Change a draft. Only drafts. If you send `lines`, they replace the ones there were."""

    def delete(self, id: str, *, idempotency_key: Optional[str] = ...) -> Object:
        """Delete a draft. Only drafts. An issued invoice is canceled with a credit note."""

    def issue(self, id: str, *, idempotency_key: Optional[str] = ..., ignore_customer_block: Optional[bool] = ...) -> Object:
        """Issue a draft. Gives it the next number, today's date and a page to pay it. It also takes the units out of stock."""

    def send(self, id: str, *, idempotency_key: Optional[str] = ..., to: Optional[str] = ..., message: Optional[str] = ...) -> Object:
        """Email an invoice. Sends it with the PDF and a button to pay. You can send it as many times as you need."""

    def mark_paid(self, id: str, *, idempotency_key: Optional[str] = ..., method: str = ..., date: Union[str, date, None] = ...) -> Object:
        """Mark as paid. For money that arrived outside Krows. Online payments are marked on their own."""

    def credit_note(self, id: str, *, idempotency_key: Optional[str] = ..., reason: str, lines: Optional[List[Dict[str, Any]]] = ..., restock: bool = ...) -> Object:
        """Create a credit note. Corrects part of an invoice or cancels it whole. It returns the credit note, already issued. If the original was unpaid and you cancel it all, it becomes `void`."""

    def pdf(self, id: str) -> bytes:
        """Download the PDF. Returns the file itself, `application/pdf`."""


class Payments:
    def create(self, *, idempotency_key: Optional[str] = ..., amount: float, method: str, description: Optional[str] = ..., customer: Optional[str] = ..., product_type: str = ..., tax_rate: Optional[str] = ..., date: Union[str, date, None] = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Record a payment. For something you already charged, in cash or on your card terminal. Krows issues its invoice and leaves it paid. To collect money online, use a payment link."""

    def list(self, *, limit: int = ..., starting_after: str = ..., customer: str = ..., method: str = ..., paid_from: Union[str, date] = ..., paid_to: Union[str, date] = ...) -> Pages:
        """List payments. Newest payment first, by the date it was paid."""

    def get(self, id: str) -> Object:
        """Get a payment."""


class PaymentLinks:
    def create(self, *, idempotency_key: Optional[str] = ..., name: str = ..., unit_price: float = ..., type: str = ..., product: Optional[str] = ..., description: Optional[str] = ..., tax_rate: float = ..., product_type: str = ..., currency: str = ..., interval: str = ..., interval_count: int = ..., trial_days: int = ..., adjustable_quantity: bool = ..., single_use: bool = ..., expires_in_days: int = ..., active: bool = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Create a link. Needs `name` and `unit_price`, or a `product`. If the company hasn't turned on online payments, it is created switched off and the answer includes `warnings`."""

    def list(self, *, limit: int = ..., starting_after: str = ..., type: str = ..., active: bool = ..., product: str = ..., external_id: str = ...) -> Pages:
        """List links."""

    def get(self, id: str) -> Object:
        """Get a link."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., name: str = ..., unit_price: float = ..., product: Optional[str] = ..., description: Optional[str] = ..., tax_rate: float = ..., product_type: str = ..., currency: str = ..., interval: str = ..., interval_count: int = ..., trial_days: int = ..., adjustable_quantity: bool = ..., active: bool = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Change a link. Those already subscribed keep the price they signed up for."""


class Subscriptions:
    def get(self, id: str) -> Object:
        """Get a subscription."""

    def list(self, *, limit: int = ..., starting_after: str = ..., status: str = ..., customer: str = ..., payment_link: str = ...) -> Pages:
        """List subscriptions."""

    def cancel(self, id: str, *, idempotency_key: Optional[str] = ..., immediately: Optional[bool] = ...) -> Object:
        """Cancel."""

    def resume(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Undo a cancellation. Only while `cancel_at_period_end` is `true`."""


class Suppliers:
    def create(self, *, idempotency_key: Optional[str] = ..., name: str, tax_id: Optional[str] = ..., country: str = ..., email: Optional[str] = ..., phone: Optional[str] = ..., contact_name: Optional[str] = ..., website: Optional[str] = ..., iban: Optional[str] = ..., category: Optional[str] = ..., notes: Optional[str] = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Create a supplier."""

    def list(self, *, limit: int = ..., starting_after: str = ..., email: str = ..., tax_id: str = ..., archived: bool = ..., external_id: str = ...) -> Pages:
        """List suppliers."""

    def get(self, id: str) -> Object:
        """Get a supplier."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., name: str = ..., tax_id: Optional[str] = ..., country: str = ..., email: Optional[str] = ..., phone: Optional[str] = ..., contact_name: Optional[str] = ..., website: Optional[str] = ..., iban: Optional[str] = ..., category: Optional[str] = ..., notes: Optional[str] = ..., archived: bool = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Change a supplier. Only the fields you send change."""


class Expenses:
    def create(self, *, idempotency_key: Optional[str] = ..., file: Union[str, bytes, IO[bytes]] = ..., filename: Optional[str] = ..., supplier: Optional[str] = ..., type: str = ..., number: Optional[str] = ..., date: Union[str, date] = ..., due_date: Union[str, date, None] = ..., description: Optional[str] = ..., category: Optional[str] = ..., currency: str = ..., taxes: Optional[List[Dict[str, Any]]] = ..., total: Optional[float] = ..., withholding_rate: float = ..., deductible: bool = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Create an expense. Needs `taxes` or `total`. It comes out approved, or waiting for approval if your company has set an amount for that."""

    def list(self, *, limit: int = ..., starting_after: str = ..., status: str = ..., supplier: str = ..., category: str = ..., date_from: Union[str, date] = ..., date_to: Union[str, date] = ..., external_id: str = ...) -> Pages:
        """List expenses."""

    def get(self, id: str) -> Object:
        """Get an expense."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., supplier: Optional[str] = ..., type: str = ..., number: Optional[str] = ..., date: Union[str, date] = ..., due_date: Union[str, date, None] = ..., description: Optional[str] = ..., category: Optional[str] = ..., currency: str = ..., taxes: Optional[List[Dict[str, Any]]] = ..., total: Optional[float] = ..., withholding_rate: float = ..., deductible: bool = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Change an expense. Until it is paid. If it was `needs_review` and nothing is missing any more, it moves on by itself."""

    def delete(self, id: str, *, idempotency_key: Optional[str] = ...) -> Object:
        """Delete an expense. Until it is paid. Its file goes with it."""

    def approve(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Approve. If your company has chosen approvers, the key must belong to one of them."""

    def reject(self, id: str, *, idempotency_key: Optional[str] = ..., reason: Optional[str] = ...) -> Object:
        """Reject."""

    def mark_paid(self, id: str, *, idempotency_key: Optional[str] = ..., method: str = ..., date: Union[str, date, None] = ..., reference: Optional[str] = ...) -> Object:
        """Mark as paid. It only records it. It doesn't move any money."""

    def file(self, id: str) -> bytes:
        """Download the file. Returns the original file, with its own type."""


class Account:
    def get(self) -> Object:
        """Get the account."""


class Accounts:
    def create(self, *, idempotency_key: Optional[str] = ..., name: str, tax_id: str, legal_name: str = ..., type: str = ..., address: Optional[str] = ..., city: Optional[str] = ..., email: Optional[str] = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Create an account. It works in test mode right away. The same `tax_id` cannot be in two of your accounts."""

    def list(self, *, external_id: str = ..., archived: str = ..., limit: int = ..., starting_after: str = ...) -> Pages:
        """List accounts."""

    def get(self, id: str) -> Object:
        """Get an account."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., name: str = ..., legal_name: str = ..., tax_id: str = ..., address: Optional[str] = ..., city: Optional[str] = ..., email: Optional[str] = ..., external_id: Optional[str] = ..., metadata: Optional[Dict[str, Any]] = ...) -> Object:
        """Change an account. Once it is authorized, `tax_id` and `legal_name` come from its documents and no longer change."""

    def delete(self, id: str, *, idempotency_key: Optional[str] = ...) -> Object:
        """Archive an account. It stops issuing at once and cannot be brought back. Its data can still be read."""

    def authorization_link(self, id: str, *, idempotency_key: Optional[str] = ..., email: str = ..., return_url: str = ..., language: str = ...) -> Object:
        """Ask for authorization. Returns a link that works for 30 days. Whoever represents the company opens it, identifies themselves and signs. Needs a card in your console."""


class WebhookEndpoints:
    def create(self, *, idempotency_key: Optional[str] = ..., url: str, events: List[str] = ..., active: bool = ...) -> Object:
        """Create an endpoint. This is the only time you will see the `secret`. Without `events`, it receives everything."""

    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """List endpoints."""

    def get(self, id: str) -> Object:
        """Get an endpoint."""

    def update(self, id: str, *, idempotency_key: Optional[str] = ..., url: str = ..., events: List[str] = ..., active: bool = ...) -> Object:
        """Change an endpoint."""

    def delete(self, id: str, *, idempotency_key: Optional[str] = ...) -> Object:
        """Delete an endpoint."""

    def test(self, id: str, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Send a test event. Sends a `test.ping`. You will see what your server answered in Developers."""


class Events:
    def list(self, *, type: str = ..., limit: int = ..., starting_after: str = ...) -> Pages:
        """List events."""

    def get(self, id: str) -> Object:
        """Get an event."""


class TestHelpers:
    payment_links: TestHelpersPaymentLinks
    def reset(self, *, idempotency_key: Optional[str] = ..., **params: Any) -> Object:
        """Start over. Deletes your sandbox and puts the sample data back."""


class Round:
    def get(self) -> Object:
        """Your round: status, goal, raised, investors, dates and contract."""


class Investments:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """List investments."""

    def get(self, id: str) -> Object:
        """One investment."""


class Milestones:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """Milestones and where each one is."""


class Rewards:
    def list(self, *, limit: int = ..., starting_after: str = ...) -> Pages:
        """Rewards for investors."""


class Team:
    people: TeamPeople
    teams: TeamTeams
    time_off: TeamTimeOff
    holidays: TeamHolidays
    clock_ins: TeamClockIns
    shifts: TeamShifts
    payments: TeamPayments
    payroll: TeamPayroll
    jobs: TeamJobs
    candidates: TeamCandidates
    contracts: TeamContracts
    documents: TeamDocuments
    tasks: TeamTasks
    performance: TeamPerformance
    surveys: TeamSurveys
    trainings: TeamTrainings
    reports: TeamReports
    metrics: TeamMetrics


class Checkout:
    sessions: CheckoutSessions


class Krows:
    webhooks: Webhooks
    customers: Customers
    products: Products
    stock_movements: StockMovements
    warehouses: Warehouses
    invoices: Invoices
    payments: Payments
    payment_links: PaymentLinks
    subscriptions: Subscriptions
    suppliers: Suppliers
    expenses: Expenses
    account: Account
    accounts: Accounts
    webhook_endpoints: WebhookEndpoints
    events: Events
    test_helpers: TestHelpers
    team: Team
    round: Round
    investments: Investments
    milestones: Milestones
    rewards: Rewards
    checkout: Checkout

    def __init__(self, key: Optional[str] = ..., *, base_url: Optional[str] = ..., timeout: float = ..., max_retries: int = ..., account: Optional[str] = ...) -> None:
        """Without a key it uses the KROWS_KEY environment variable. With a developer key, account is the company every request is for."""

    def with_account(self, account: str) -> "Krows":
        """The same key acting for one of your accounts. Only for developer keys: https://developers.krows.app/platform/"""

    def request(self, method: str, path: str, params: Optional[Dict[str, Any]] = ..., *, idempotency_key: Optional[str] = ...) -> Object:
        """Any route, including ones newer than this version of the library."""
