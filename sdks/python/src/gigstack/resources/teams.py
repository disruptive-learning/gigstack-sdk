from __future__ import annotations

from collections.abc import AsyncIterator, Iterator, Mapping
from typing import Any

from .._files import FileInput, coerce_file_upload
from .._pagination import Page, async_auto_paging_iter, auto_paging_iter
from ..types.models import RequestOptions
from ._base import AsyncResource, SyncResource


class TeamsResource(SyncResource):
    """Synchronous gigstack API v2 Teams resource (44 endpoints)."""

    def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List teams (GET /v2/teams)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/teams",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list(page_params, options=options)

        return auto_paging_iter(_fetch, params, "next")

    def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create team (POST /v2/teams)."""
        return self._transport.request(
            "POST",
            "/teams",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Delete team (DELETE /v2/teams/{id})."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team (GET /v2/teams/{id})."""
        return self._transport.request(
            "GET",
            "/teams/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def update(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update team (PUT /v2/teams/{id})."""
        return self._transport.request(
            "PUT",
            "/teams/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def add_member(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Add team member (POST /v2/teams/{id}/add-member)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/add-member",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_api_logs(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List API logs (GET /v2/teams/{id}/api-logs)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/teams/{id}/api-logs",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_api_logs_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_api_logs()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_api_logs(id, page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")

    def retrieve_api_log(
        self,
        id: str,
        log_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read one API log (GET /v2/teams/{id}/api-logs/{logId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/api-logs/{logId}",
            path_params={"id": id, "logId": log_id},
            params=params,
            options=options,
        )

    def prepare_customer_portal_operation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare a customer portal operation (POST /v2/teams/{id}/customer-portal-operations)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/customer-portal-operations",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def cancel_customer_portal_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel a customer portal operation (DELETE /v2/teams/{id}/customer-portal-operations/{operationId})."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/customer-portal-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def retrieve_customer_portal_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a customer portal operation (GET /v2/teams/{id}/customer-portal-operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/customer-portal-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def deactivate(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Deactivate a business (dar de baja) (POST /v2/teams/{id}/deactivate)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/deactivate",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def get_email_templates(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read email template defaults (GET /v2/teams/{id}/email-templates)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/email-templates",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def list_invitations(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List team invitations (GET /v2/teams/{id}/invitations)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/invitations",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def create_invitation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Invite a member (POST /v2/teams/{id}/invitations)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/invitations",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def revoke_invitation(
        self,
        id: str,
        invite_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke team invitation (DELETE /v2/teams/{id}/invitations/{inviteId})."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/invitations/{inviteId}",
            path_params={"id": id, "inviteId": invite_id},
            params=params,
            options=options,
        )

    def retrieve_invitation(
        self,
        id: str,
        invite_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team invitation (GET /v2/teams/{id}/invitations/{inviteId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/invitations/{inviteId}",
            path_params={"id": id, "inviteId": invite_id},
            params=params,
            options=options,
        )

    def resend_invitation(
        self,
        id: str,
        invite_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Resend invitation email (POST /v2/teams/{id}/invitations/{inviteId}/resend)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/invitations/{inviteId}/resend",
            path_params={"id": id, "inviteId": invite_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def prepare_invoice_portal_operation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare an invoice portal operation (POST /v2/teams/{id}/invoice-portal-operations)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/invoice-portal-operations",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def cancel_invoice_portal_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel an invoice portal operation (DELETE /v2/teams/{id}/invoice-portal-operations/{operationId})."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/invoice-portal-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def retrieve_invoice_portal_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get an invoice portal operation (GET /v2/teams/{id}/invoice-portal-operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/invoice-portal-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def sign_manifest(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Sign manifest document (POST /v2/teams/{id}/manifest/sign)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/manifest/sign",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_members(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List team members (GET /v2/teams/{id}/members)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/members",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def remove_member(
        self,
        id: str,
        member_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove team member (DELETE /v2/teams/{id}/members/{memberId})."""
        return self._transport.request(
            "DELETE",
            "/teams/{id}/members/{memberId}",
            path_params={"id": id, "memberId": member_id},
            params=params,
            options=options,
        )

    def update_member(
        self,
        id: str,
        member_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update member role or permissions (PATCH /v2/teams/{id}/members/{memberId})."""
        return self._transport.request(
            "PATCH",
            "/teams/{id}/members/{memberId}",
            path_params={"id": id, "memberId": member_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_onboarding(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team onboarding status (GET /v2/teams/{id}/onboarding)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/onboarding",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def get_onboarding_url(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team onboarding URL (GET /v2/teams/{id}/onboarding-url)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/onboarding-url",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def create_portal_access_token(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a portal access token (POST /v2/teams/{id}/portal-access-token). Deprecated."""
        return self._transport.request(
            "POST",
            "/teams/{id}/portal-access-token",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def reactivate(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reactivate a business (POST /v2/teams/{id}/reactivate)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/reactivate",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    def remove_member_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove team member (deprecated) (POST /v2/teams/{id}/remove-member). Deprecated."""
        return self._transport.request(
            "POST",
            "/teams/{id}/remove-member",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def connect_sat(
        self,
        id: str,
        *,
        cert: FileInput,
        key: FileInput,
        key_pass: str,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload SAT CSD certificates (POST /v2/teams/{id}/sat-connection)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/sat-connection",
            path_params={"id": id},
            params=params,
            files={"cert": coerce_file_upload(cert, default_filename="cert.cer"), "key": coerce_file_upload(key, default_filename="key.key")},
            form_fields={"keyPass": key_pass},
            content_type="multipart/form-data",
            options=options,
        )

    def get_series(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team series (GET /v2/teams/{id}/series)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/series",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def create_series(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create team series (POST /v2/teams/{id}/series)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/series",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def update_series(
        self,
        id: str,
        series_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update team series (PUT /v2/teams/{id}/series/{seriesId})."""
        return self._transport.request(
            "PUT",
            "/teams/{id}/series/{seriesId}",
            path_params={"id": id, "seriesId": series_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_settings(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team settings (GET /v2/teams/{id}/settings)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/settings",
            path_params={"id": id},
            params=params,
            options=options,
        )

    def update_settings(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update team settings (PUT /v2/teams/{id}/settings)."""
        return self._transport.request(
            "PUT",
            "/teams/{id}/settings",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def transfer_ownership(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Transfer team ownership (POST /v2/teams/{id}/transfer-ownership). Deprecated."""
        return self._transport.request(
            "POST",
            "/teams/{id}/transfer-ownership",
            path_params={"id": id},
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    def create_vendor(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create vendor account (POST /v2/teams/{id}/vendors)."""
        return self._transport.request(
            "POST",
            "/teams/{id}/vendors",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def get_vendor_onboarding_capability(
        self,
        id: str,
        vendor_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read safe vendor capability status (GET /v2/teams/{id}/vendors/{vendorId}/onboarding-capability)."""
        return self._transport.request(
            "GET",
            "/teams/{id}/vendors/{vendorId}/onboarding-capability",
            path_params={"id": id, "vendorId": vendor_id},
            params=params,
            options=options,
        )

    def retrieve_vendor_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read vendor creation operation (GET /v2/teams/{id}/vendors/operations/{operationId})."""
        return self._transport.request(
            "GET",
            "/teams/{id}/vendors/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/teams/health)."""
        return self._transport.request(
            "GET",
            "/teams/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    def accept_invitation(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Accept team invitation (POST /v2/teams/invitations/accept)."""
        return self._transport.request(
            "POST",
            "/teams/invitations/accept",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def decline_invitation(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Decline team invitation (POST /v2/teams/invitations/decline)."""
        return self._transport.request(
            "POST",
            "/teams/invitations/decline",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    def list_inbox_invitations(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List current recipient invitation inbox (GET /v2/teams/invitations/inbox)."""
        result: Page[Any] = self._transport.request(
            "GET",
            "/teams/invitations/inbox",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_inbox_invitations_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Iterator[Any]:
        """Synchronously auto-paginate all items from list_inbox_invitations()."""
        def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return self.list_inbox_invitations(page_params, options=options)

        return auto_paging_iter(_fetch, params, "cursor")


class AsyncTeamsResource(AsyncResource):
    """Asynchronous gigstack API v2 Teams resource (44 endpoints)."""

    async def list(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List teams (GET /v2/teams)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/teams",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "next")

    async def create(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create team (POST /v2/teams)."""
        return await self._transport.request(
            "POST",
            "/teams",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def delete(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Delete team (DELETE /v2/teams/{id})."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def retrieve(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team (GET /v2/teams/{id})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def update(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update team (PUT /v2/teams/{id})."""
        return await self._transport.request(
            "PUT",
            "/teams/{id}",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def add_member(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Add team member (POST /v2/teams/{id}/add-member)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/add-member",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_api_logs(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List API logs (GET /v2/teams/{id}/api-logs)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/teams/{id}/api-logs",
            path_params={"id": id},
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_api_logs_auto_paging(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_api_logs()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_api_logs(id, page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")

    async def retrieve_api_log(
        self,
        id: str,
        log_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read one API log (GET /v2/teams/{id}/api-logs/{logId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/api-logs/{logId}",
            path_params={"id": id, "logId": log_id},
            params=params,
            options=options,
        )

    async def prepare_customer_portal_operation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare a customer portal operation (POST /v2/teams/{id}/customer-portal-operations)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/customer-portal-operations",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def cancel_customer_portal_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel a customer portal operation (DELETE /v2/teams/{id}/customer-portal-operations/{operationId})."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/customer-portal-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def retrieve_customer_portal_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get a customer portal operation (GET /v2/teams/{id}/customer-portal-operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/customer-portal-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def deactivate(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Deactivate a business (dar de baja) (POST /v2/teams/{id}/deactivate)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/deactivate",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def get_email_templates(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read email template defaults (GET /v2/teams/{id}/email-templates)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/email-templates",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def list_invitations(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List team invitations (GET /v2/teams/{id}/invitations)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/invitations",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def create_invitation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Invite a member (POST /v2/teams/{id}/invitations)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/invitations",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def revoke_invitation(
        self,
        id: str,
        invite_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Revoke team invitation (DELETE /v2/teams/{id}/invitations/{inviteId})."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/invitations/{inviteId}",
            path_params={"id": id, "inviteId": invite_id},
            params=params,
            options=options,
        )

    async def retrieve_invitation(
        self,
        id: str,
        invite_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team invitation (GET /v2/teams/{id}/invitations/{inviteId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/invitations/{inviteId}",
            path_params={"id": id, "inviteId": invite_id},
            params=params,
            options=options,
        )

    async def resend_invitation(
        self,
        id: str,
        invite_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Resend invitation email (POST /v2/teams/{id}/invitations/{inviteId}/resend)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/invitations/{inviteId}/resend",
            path_params={"id": id, "inviteId": invite_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def prepare_invoice_portal_operation(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Prepare an invoice portal operation (POST /v2/teams/{id}/invoice-portal-operations)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/invoice-portal-operations",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def cancel_invoice_portal_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Cancel an invoice portal operation (DELETE /v2/teams/{id}/invoice-portal-operations/{operationId})."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/invoice-portal-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def retrieve_invoice_portal_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get an invoice portal operation (GET /v2/teams/{id}/invoice-portal-operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/invoice-portal-operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def sign_manifest(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Sign manifest document (POST /v2/teams/{id}/manifest/sign)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/manifest/sign",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_members(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """List team members (GET /v2/teams/{id}/members)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/members",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def remove_member(
        self,
        id: str,
        member_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove team member (DELETE /v2/teams/{id}/members/{memberId})."""
        return await self._transport.request(
            "DELETE",
            "/teams/{id}/members/{memberId}",
            path_params={"id": id, "memberId": member_id},
            params=params,
            options=options,
        )

    async def update_member(
        self,
        id: str,
        member_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update member role or permissions (PATCH /v2/teams/{id}/members/{memberId})."""
        return await self._transport.request(
            "PATCH",
            "/teams/{id}/members/{memberId}",
            path_params={"id": id, "memberId": member_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_onboarding(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team onboarding status (GET /v2/teams/{id}/onboarding)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/onboarding",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def get_onboarding_url(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team onboarding URL (GET /v2/teams/{id}/onboarding-url)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/onboarding-url",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def create_portal_access_token(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create a portal access token (POST /v2/teams/{id}/portal-access-token). Deprecated."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/portal-access-token",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def reactivate(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Reactivate a business (POST /v2/teams/{id}/reactivate)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/reactivate",
            path_params={"id": id},
            params=params,
            body=body,
            options=options,
        )

    async def remove_member_legacy(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Remove team member (deprecated) (POST /v2/teams/{id}/remove-member). Deprecated."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/remove-member",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def connect_sat(
        self,
        id: str,
        *,
        cert: FileInput,
        key: FileInput,
        key_pass: str,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Upload SAT CSD certificates (POST /v2/teams/{id}/sat-connection)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/sat-connection",
            path_params={"id": id},
            params=params,
            files={"cert": coerce_file_upload(cert, default_filename="cert.cer"), "key": coerce_file_upload(key, default_filename="key.key")},
            form_fields={"keyPass": key_pass},
            content_type="multipart/form-data",
            options=options,
        )

    async def get_series(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team series (GET /v2/teams/{id}/series)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/series",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def create_series(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create team series (POST /v2/teams/{id}/series)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/series",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def update_series(
        self,
        id: str,
        series_id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update team series (PUT /v2/teams/{id}/series/{seriesId})."""
        return await self._transport.request(
            "PUT",
            "/teams/{id}/series/{seriesId}",
            path_params={"id": id, "seriesId": series_id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_settings(
        self,
        id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Get team settings (GET /v2/teams/{id}/settings)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/settings",
            path_params={"id": id},
            params=params,
            options=options,
        )

    async def update_settings(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Update team settings (PUT /v2/teams/{id}/settings)."""
        return await self._transport.request(
            "PUT",
            "/teams/{id}/settings",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def transfer_ownership(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Transfer team ownership (POST /v2/teams/{id}/transfer-ownership). Deprecated."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/transfer-ownership",
            path_params={"id": id},
            params=params,
            body=body,
            unwrap_mode="raw",
            options=options,
        )

    async def create_vendor(
        self,
        id: str,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Create vendor account (POST /v2/teams/{id}/vendors)."""
        return await self._transport.request(
            "POST",
            "/teams/{id}/vendors",
            path_params={"id": id},
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def get_vendor_onboarding_capability(
        self,
        id: str,
        vendor_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read safe vendor capability status (GET /v2/teams/{id}/vendors/{vendorId}/onboarding-capability)."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/vendors/{vendorId}/onboarding-capability",
            path_params={"id": id, "vendorId": vendor_id},
            params=params,
            options=options,
        )

    async def retrieve_vendor_operation(
        self,
        id: str,
        operation_id: str,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Read vendor creation operation (GET /v2/teams/{id}/vendors/operations/{operationId})."""
        return await self._transport.request(
            "GET",
            "/teams/{id}/vendors/operations/{operationId}",
            path_params={"id": id, "operationId": operation_id},
            params=params,
            options=options,
        )

    async def health(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Any:
        """Health check (GET /v2/teams/health)."""
        return await self._transport.request(
            "GET",
            "/teams/health",
            params=params,
            auth="none",
            unwrap_mode="raw",
            options=options,
        )

    async def accept_invitation(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Accept team invitation (POST /v2/teams/invitations/accept)."""
        return await self._transport.request(
            "POST",
            "/teams/invitations/accept",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def decline_invitation(
        self,
        body: Mapping[str, Any] | None = None,
        *,
        params: Mapping[str, Any] | None = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Decline team invitation (POST /v2/teams/invitations/decline)."""
        return await self._transport.request(
            "POST",
            "/teams/invitations/decline",
            params=params,
            body=body,
            content_type="application/json",
            options=options,
        )

    async def list_inbox_invitations(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> Page[Any]:
        """List current recipient invitation inbox (GET /v2/teams/invitations/inbox)."""
        result: Page[Any] = await self._transport.request(
            "GET",
            "/teams/invitations/inbox",
            params=params,
            unwrap_mode="page",
            options=options,
        )
        return result

    def list_inbox_invitations_auto_paging(
        self,
        params: Mapping[str, Any] | None = None,
        *,
        options: RequestOptions | None = None,
    ) -> AsyncIterator[Any]:
        """Asynchronously auto-paginate all items from list_inbox_invitations()."""
        async def _fetch(page_params: dict[str, Any]) -> Page[Any]:
            return await self.list_inbox_invitations(page_params, options=options)

        return async_auto_paging_iter(_fetch, params, "cursor")
