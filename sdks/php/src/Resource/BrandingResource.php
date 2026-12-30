<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * Branding endpoints (7 operations).
 */
final class BrandingResource extends AbstractResource
{
    /**
     * Read team branding
     *
     * GET /v2/teams/{id}/brand (accountBrandGet)
     *
     * @param array<string, mixed> $query
     */
    public function get(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/brand', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Update supplied team branding fields
     *
     * PATCH /v2/teams/{id}/brand (accountBrandUpdate)
     *
     * @param array<string, mixed> $params
     */
    public function update(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PATCH',
            relativePath: $this->buildPath('/teams/{id}/brand', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Analyze website brand voice without saving
     *
     * POST /v2/teams/{id}/brand/analyze-voice (accountBrandAnalyzeVoice)
     *
     * @param array<string, mixed> $params
     */
    public function analyzeVoice(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/brand/analyze-voice', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Remove team logo
     *
     * DELETE /v2/teams/{id}/brand/logo (accountBrandLogoDelete)
     *
     * @param array<string, mixed> $params
     */
    public function deleteLogo(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'DELETE',
            relativePath: $this->buildPath('/teams/{id}/brand/logo', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Upload team logo
     *
     * POST /v2/teams/{id}/brand/logo (accountBrandLogoUpload)
     *
     * @param array<string, mixed> $params
     */
    public function uploadLogo(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: $this->buildPath('/teams/{id}/brand/logo', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'multipart/form-data',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Read customer portal registration
     *
     * GET /v2/teams/{id}/customer-portal (accountPortalGet)
     *
     * @param array<string, mixed> $query
     */
    public function getCustomerPortal(string $id, array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: $this->buildPath('/teams/{id}/customer-portal', ['id' => $id]),
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: null,
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Register or rename customer portal
     *
     * PUT /v2/teams/{id}/customer-portal (accountPortalSet)
     *
     * @param array<string, mixed> $params
     */
    public function setCustomerPortal(string $id, array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'PUT',
            relativePath: $this->buildPath('/teams/{id}/customer-portal', ['id' => $id]),
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_BEARER,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
