<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Gigstack\Http\Transport;
use Gigstack\RequestOptions;

/**
 * Auth endpoints (4 operations).
 */
final class AuthResource extends AbstractResource
{
    /**
     * Health check
     *
     * GET /v2/auth/health (authHealth)
     *
     * @param array<string, mixed> $query
     */
    public function health(array $query = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'GET',
            relativePath: '/auth/health',
            query: $query,
            body: null,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: null,
            unwrapMode: Transport::UNWRAP_RAW,
        );
    }

    /**
     * Exchange an approved browser request for a test-only account
     *
     * POST /v2/auth/sandbox (createAgentSandbox)
     *
     * @param array<string, mixed> $params
     */
    public function createSandbox(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/auth/sandbox',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Claim a sandbox with the emailed code
     *
     * POST /v2/auth/sandbox/claim (claimAgentSandbox)
     *
     * @param array<string, mixed> $params
     */
    public function claimSandbox(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/auth/sandbox/claim',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }

    /**
     * Browser verification for new agent accounts
     *
     * POST /v2/auth/sandbox/verify (verifyAgentSandbox)
     *
     * @param array<string, mixed> $params
     */
    public function verifySandbox(array $params = [], ?RequestOptions $options = null): mixed
    {
        return $this->sendRequest(
            method: 'POST',
            relativePath: '/auth/sandbox/verify',
            query: [],
            body: $params,
            options: $options,
            auth: Transport::AUTH_NONE,
            contentType: 'application/json',
            unwrapMode: Transport::UNWRAP_DATA,
        );
    }
}
