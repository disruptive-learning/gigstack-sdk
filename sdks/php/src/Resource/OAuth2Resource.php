<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * OAuth 2.0 endpoints (7 operations).
 */
final class OAuth2Resource extends AbstractResource
{
    /**
     * Initiate OAuth 2.0 PKCE authorization consent flow
     *
     * GET /v2/oauth2/authorize (oauth2Authorize)
     *
     * @param array<string, mixed> $query
     */
    public function authorize(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/oauth2/authorize',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_OAUTH2_PUBLIC,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Rotate refresh token via query params (legacy; prefer POST)
     *
     * GET /v2/oauth2/refresh (oauth2Refresh)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $query
     */
    public function refreshLegacy(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/oauth2/refresh',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_OAUTH2_PUBLIC,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Rotate refresh token and obtain fresh live/test access tokens
     *
     * POST /v2/oauth2/refresh (oauth2RefreshPost)
     *
     * @param array<string, mixed> $params
     */
    public function refresh(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/oauth2/refresh',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_OAUTH2_PUBLIC,
            contentType: 'application/x-www-form-urlencoded',
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Revoke an OAuth token via query params (legacy; prefer POST)
     *
     * GET /v2/oauth2/revoke (oauth2Revoke)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $query
     */
    public function revokeLegacy(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/oauth2/revoke',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_OAUTH2_PUBLIC,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Revoke an OAuth access or refresh token (and its paired token)
     *
     * POST /v2/oauth2/revoke (oauth2RevokePost)
     *
     * @param array<string, mixed> $params
     */
    public function revoke(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/oauth2/revoke',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_OAUTH2_PUBLIC,
            contentType: 'application/x-www-form-urlencoded',
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Exchange authorization code via query params (legacy; prefer POST)
     *
     * GET /v2/oauth2/token (oauth2Token)
     * @deprecated Endpoint is deprecated in gigstack API v2.
     *
     * @param array<string, mixed> $query
     */
    public function tokenLegacy(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/oauth2/token',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_OAUTH2_PUBLIC,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Exchange authorization code + PKCE verifier for live/test access tokens and refresh token
     *
     * POST /v2/oauth2/token (oauth2TokenPost)
     *
     * @param array<string, mixed> $params
     */
    public function token(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/oauth2/token',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_OAUTH2_PUBLIC,
            contentType: 'application/x-www-form-urlencoded',
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }
}
