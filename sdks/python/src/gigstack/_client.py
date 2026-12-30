from __future__ import annotations

from collections.abc import Awaitable, Mapping
from typing import Any, Callable

import httpx

from ._files import FileUpload
from ._http import AsyncTransport, AuthMode, ContentTypeMode, SyncTransport, UnwrapMode
from .resources import (
    AccountApprovalsResource,
    APIKeysResource,
    AsyncAccountApprovalsResource,
    AsyncAPIKeysResource,
    AsyncAuthResource,
    AsyncBillingResource,
    AsyncBrandingResource,
    AsyncClientsResource,
    AsyncDocumentsResource,
    AsyncEmailDomainResource,
    AsyncFiscalHandoffResource,
    AsyncGoogleSheetsResource,
    AsyncIntegrationsResource,
    AsyncInvoicesResource,
    AsyncJourneyGroupsResource,
    AsyncJourneysResource,
    AsyncOAuth2Resource,
    AsyncPaymentsResource,
    AsyncPayrollResource,
    AsyncPlatformPayoutsResource,
    AsyncPricingResource,
    AsyncProviderSetupResource,
    AsyncReceiptsResource,
    AsyncRetentionsResource,
    AsyncSatBulkDownloadResource,
    AsyncSatCatalogsResource,
    AsyncSatListsResource,
    AsyncServicesResource,
    AsyncTeamsResource,
    AsyncUsersResource,
    AsyncWebhooksResource,
    AsyncYourAccountResource,
    AuthResource,
    BillingResource,
    BrandingResource,
    ClientsResource,
    DocumentsResource,
    EmailDomainResource,
    FiscalHandoffResource,
    GoogleSheetsResource,
    IntegrationsResource,
    InvoicesResource,
    JourneyGroupsResource,
    JourneysResource,
    OAuth2Resource,
    PaymentsResource,
    PayrollResource,
    PlatformPayoutsResource,
    PricingResource,
    ProviderSetupResource,
    ReceiptsResource,
    RetentionsResource,
    SatBulkDownloadResource,
    SatCatalogsResource,
    SatListsResource,
    ServicesResource,
    TeamsResource,
    UsersResource,
    WebhooksResource,
    YourAccountResource,
)
from .types.models import RawResponse, RequestOptions


class Gigstack:
    """Synchronous client for the gigstack API v2."""

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        timeout: float = 60.0,
        max_retries: int = 2,
        team: str | None = None,
        default_headers: Mapping[str, str] | None = None,
        http_client: httpx.Client | None = None,
        _sleep: Callable[[float], None] | None = None,
        _rand: Callable[[], float] | None = None,
    ) -> None:
        self._transport = SyncTransport(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            team=team,
            default_headers=default_headers,
            http_client=http_client,
            _sleep=_sleep,
            _rand=_rand,
        )

        self.account_approvals = AccountApprovalsResource(self._transport)
        self.api_keys = APIKeysResource(self._transport)
        self.auth = AuthResource(self._transport)
        self.billing = BillingResource(self._transport)
        self.branding = BrandingResource(self._transport)
        self.clients = ClientsResource(self._transport)
        self.documents = DocumentsResource(self._transport)
        self.email_domain = EmailDomainResource(self._transport)
        self.fiscal_handoff = FiscalHandoffResource(self._transport)
        self.google_sheets = GoogleSheetsResource(self._transport)
        self.integrations = IntegrationsResource(self._transport)
        self.invoices = InvoicesResource(self._transport)
        self.journey_groups = JourneyGroupsResource(self._transport)
        self.journeys = JourneysResource(self._transport)
        self.oauth2 = OAuth2Resource(self._transport)
        self.payments = PaymentsResource(self._transport)
        self.payroll = PayrollResource(self._transport)
        self.platform_payouts = PlatformPayoutsResource(self._transport)
        self.pricing = PricingResource(self._transport)
        self.provider_setup = ProviderSetupResource(self._transport)
        self.receipts = ReceiptsResource(self._transport)
        self.retentions = RetentionsResource(self._transport)
        self.sat_bulk_download = SatBulkDownloadResource(self._transport)
        self.sat_catalogs = SatCatalogsResource(self._transport)
        self.sat_lists = SatListsResource(self._transport)
        self.services = ServicesResource(self._transport)
        self.teams = TeamsResource(self._transport)
        self.users = UsersResource(self._transport)
        self.webhooks = WebhooksResource(self._transport)
        self.your_account = YourAccountResource(self._transport)

    @property
    def base_url(self) -> str:
        return self._transport.base_url

    @property
    def team(self) -> str | None:
        return self._transport.team

    def raw_request(
        self,
        method: str,
        path: str,
        *,
        path_params: Mapping[str, str] | None = None,
        params: Mapping[str, Any] | None = None,
        body: Mapping[str, Any] | None = None,
        files: Mapping[str, FileUpload] | None = None,
        form_fields: Mapping[str, Any] | None = None,
        content_type: ContentTypeMode | None = None,
        auth: AuthMode = "bearer",
        unwrap_mode: UnwrapMode = "raw",
        options: RequestOptions | None = None,
    ) -> RawResponse:
        """Send an HTTP request and return the full RawResponse (status, headers, raw envelope)."""
        response: RawResponse = self._transport.request(
            method,
            path,
            path_params=path_params,
            params=params,
            body=body,
            files=files,
            form_fields=form_fields,
            content_type=content_type,
            auth=auth,
            unwrap_mode=unwrap_mode,
            options=options,
            raw_envelope=True,
        )
        return response

    def close(self) -> None:
        """Close the underlying synchronous HTTP client if owned by this instance."""
        self._transport.close()

    def __enter__(self) -> Gigstack:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close()

    def __repr__(self) -> str:
        # Never expose api_key in repr or debug output.
        return f"Gigstack(base_url={self.base_url!r}, team={self.team!r})"


class AsyncGigstack:
    """Asynchronous client for the gigstack API v2."""

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        timeout: float = 60.0,
        max_retries: int = 2,
        team: str | None = None,
        default_headers: Mapping[str, str] | None = None,
        http_client: httpx.AsyncClient | None = None,
        _async_sleep: Callable[[float], Awaitable[None]] | None = None,
        _rand: Callable[[], float] | None = None,
    ) -> None:
        self._transport = AsyncTransport(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
            max_retries=max_retries,
            team=team,
            default_headers=default_headers,
            http_client=http_client,
            _async_sleep=_async_sleep,
            _rand=_rand,
        )

        self.account_approvals = AsyncAccountApprovalsResource(self._transport)
        self.api_keys = AsyncAPIKeysResource(self._transport)
        self.auth = AsyncAuthResource(self._transport)
        self.billing = AsyncBillingResource(self._transport)
        self.branding = AsyncBrandingResource(self._transport)
        self.clients = AsyncClientsResource(self._transport)
        self.documents = AsyncDocumentsResource(self._transport)
        self.email_domain = AsyncEmailDomainResource(self._transport)
        self.fiscal_handoff = AsyncFiscalHandoffResource(self._transport)
        self.google_sheets = AsyncGoogleSheetsResource(self._transport)
        self.integrations = AsyncIntegrationsResource(self._transport)
        self.invoices = AsyncInvoicesResource(self._transport)
        self.journey_groups = AsyncJourneyGroupsResource(self._transport)
        self.journeys = AsyncJourneysResource(self._transport)
        self.oauth2 = AsyncOAuth2Resource(self._transport)
        self.payments = AsyncPaymentsResource(self._transport)
        self.payroll = AsyncPayrollResource(self._transport)
        self.platform_payouts = AsyncPlatformPayoutsResource(self._transport)
        self.pricing = AsyncPricingResource(self._transport)
        self.provider_setup = AsyncProviderSetupResource(self._transport)
        self.receipts = AsyncReceiptsResource(self._transport)
        self.retentions = AsyncRetentionsResource(self._transport)
        self.sat_bulk_download = AsyncSatBulkDownloadResource(self._transport)
        self.sat_catalogs = AsyncSatCatalogsResource(self._transport)
        self.sat_lists = AsyncSatListsResource(self._transport)
        self.services = AsyncServicesResource(self._transport)
        self.teams = AsyncTeamsResource(self._transport)
        self.users = AsyncUsersResource(self._transport)
        self.webhooks = AsyncWebhooksResource(self._transport)
        self.your_account = AsyncYourAccountResource(self._transport)

    @property
    def base_url(self) -> str:
        return self._transport.base_url

    @property
    def team(self) -> str | None:
        return self._transport.team

    async def raw_request(
        self,
        method: str,
        path: str,
        *,
        path_params: Mapping[str, str] | None = None,
        params: Mapping[str, Any] | None = None,
        body: Mapping[str, Any] | None = None,
        files: Mapping[str, FileUpload] | None = None,
        form_fields: Mapping[str, Any] | None = None,
        content_type: ContentTypeMode | None = None,
        auth: AuthMode = "bearer",
        unwrap_mode: UnwrapMode = "raw",
        options: RequestOptions | None = None,
    ) -> RawResponse:
        """Send an async HTTP request and return the full RawResponse (status, headers, raw envelope)."""
        response: RawResponse = await self._transport.request(
            method,
            path,
            path_params=path_params,
            params=params,
            body=body,
            files=files,
            form_fields=form_fields,
            content_type=content_type,
            auth=auth,
            unwrap_mode=unwrap_mode,
            options=options,
            raw_envelope=True,
        )
        return response

    async def aclose(self) -> None:
        """Close the underlying asynchronous HTTP client if owned by this instance."""
        await self._transport.aclose()

    async def __aenter__(self) -> AsyncGigstack:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        await self.aclose()

    def __repr__(self) -> str:
        # Never expose api_key in repr or debug output.
        return f"AsyncGigstack(base_url={self.base_url!r}, team={self.team!r})"
