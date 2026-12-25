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

