from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, TypedDict


@dataclass(frozen=True)
class RequestOptions:
    """Per-request overrides for any gigstack API v2 call."""

    team: str | None = None
    idempotency_key: str | None = None
    timeout: float | None = None
    max_retries: int | None = None
    extra_headers: dict[str, str] | None = None
    retry_writes: bool = False


@dataclass(frozen=True)
class RawResponse:
    """Raw HTTP response returned by client.raw_request(...)."""

    status_code: int
    headers: dict[str, str]
    data: Any
    content: bytes = field(repr=False)


class Address(TypedDict, total=False):
    street: str
    exterior: str
    interior: str
    neighborhood: str
    city: str
    municipality: str
    state: str
    country: str
    zip: str


class Client(TypedDict, total=False):
    id: str
    name: str
    company: str
    email: str
    phone: str
    tax_id: str
    tax_system: str
    address: Address
    livemode: bool
    created_at: int
    metadata: dict[str, Any]


class InvoiceItem(TypedDict, total=False):
    description: str
    product_key: str
    unit_key: str
    unit_name: str
    quantity: float
    price: float
    discount: float
    tax_included: bool
    taxes: list[dict[str, Any]]


class Invoice(TypedDict, total=False):
    id: str
    uuid: str
    type: str
    status: str
    series: str
    folio_number: int
    total: float
    subtotal: float
    currency: str
    payment_form: str
    payment_method: str
    use: str
    client: dict[str, Any]
    items: list[InvoiceItem]
    livemode: bool
    created_at: int
    metadata: dict[str, Any]


class Payment(TypedDict, total=False):
    id: str
    status: str
    total: float
    currency: str
    payment_form: str
    client: str
    invoice: str
    livemode: bool
    created_at: int
    metadata: dict[str, Any]


class Receipt(TypedDict, total=False):
    id: str
    status: str
    total: float
    currency: str
    client: str
    invoice: str
    livemode: bool
    created_at: int
    metadata: dict[str, Any]


class Service(TypedDict, total=False):
    id: str
    description: str
    product_key: str
    unit_key: str
    unit_name: str
    price: float
    tax_included: bool
    taxes: list[dict[str, Any]]
    livemode: bool
    created_at: int


class Team(TypedDict, total=False):
    id: str
    name: str
    alias: str
    tax_id: str
    tax_system: str
    livemode: bool
    is_master_team: bool
    created_at: int


class WebhookEndpoint(TypedDict, total=False):
    id: str
    url: str
    events: list[str]
    version: str
    mode: str
    active: bool
    secret: str
    created_at: int


class WebhookEvent(TypedDict, total=False):
    id: str
    type: str
    event: str
    created: int
    created_at: int
    livemode: bool
    data: dict[str, Any]


class PayrollReceipt(TypedDict, total=False):
    id: str
    uuid: str
    status: str
    employee: dict[str, Any]
    total: float
    livemode: bool
    created_at: int


class Retention(TypedDict, total=False):
    id: str
    uuid: str
    status: str
    total: float
    livemode: bool
    created_at: int


class ApiKey(TypedDict, total=False):
    keyid: str
    id: str
    type: str
    team: str
    livemode: bool
    valid: bool
    timestamp: int
