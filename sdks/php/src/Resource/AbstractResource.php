<?php

declare(strict_types=1);

namespace Gigstack\Resource;

use Generator;
use Gigstack\Exception\ApiException;
use Gigstack\Files\BinaryFile;
use Gigstack\Http\HttpResponse;
use Gigstack\Http\Transport;
use Gigstack\Pagination\AutoPaginator;
use Gigstack\Pagination\Page;
use Gigstack\RequestOptions;

abstract class AbstractResource
{
    public function __construct(
        protected readonly Transport $transport,
    ) {
    }

    /**
     * Interpolate validated, URL-encoded path parameters into a relative API path.
     *
     * @param array<string, string> $params
     */
    protected function buildPath(string $template, array $params = []): string
    {
        $path = $template;
        foreach ($params as $name => $value) {
            $encoded = Transport::encodePathParam($value, $name);
            $path = str_replace('{' . $name . '}', $encoded, $path);
        }
        return $path;
    }

    /**
     * @param array<string, mixed>      $query
     * @param array<string, mixed>|null $body
     */
    protected function sendRequest(
        string $method,
        string $relativePath,
        array $query = [],
        ?array $body = null,
        ?RequestOptions $options = null,
        string $auth = Transport::AUTH_BEARER,
        ?string $contentType = null,
        string $unwrapMode = Transport::UNWRAP_DATA,
    ): mixed {
        return $this->transport->request(
            method: $method,
            relativePath: $relativePath,
            query: $query,
            body: $body,
            options: $options,
            auth: $auth,
            contentType: $contentType,
            unwrapMode: $unwrapMode,
        );
    }

    /**
     * @param array<string, mixed> $query
     */
    protected function sendPageRequest(
        string $relativePath,
        string $paginationStyle,
        array $query = [],
        ?RequestOptions $options = null,
        string $auth = Transport::AUTH_BEARER,
    ): Page {
        $result = $this->transport->request(
            method: 'GET',
            relativePath: $relativePath,
            query: $query,
            body: null,
            options: $options,
            auth: $auth,
            contentType: null,
            unwrapMode: Transport::UNWRAP_PAGE,
            paginationStyle: $paginationStyle,
        );

        if (!$result instanceof Page) {
            return new Page([], false, null, null, null, null, null, null, $paginationStyle);
        }

        return $result;
    }

    /**
     * @param array<string, mixed> $query
     * @return Generator<int, mixed, mixed, void>
     */
    protected function sendAutoPaginate(
        string $relativePath,
        string $paginationStyle,
        array $query = [],
        ?RequestOptions $options = null,
        string $auth = Transport::AUTH_BEARER,
    ): Generator {
        return AutoPaginator::iterate(
            fn (array $pageQuery): Page => $this->sendPageRequest(
                relativePath: $relativePath,
                paginationStyle: $paginationStyle,
                query: $pageQuery,
                options: $options,
                auth: $auth,
            ),
            $paginationStyle,
            $query,
        );
    }

    /**
     * @param array<string, mixed>      $query
     * @param array<string, mixed>|null $body
     */
    protected function sendRawRequest(
        string $method,
        string $relativePath,
        array $query = [],
        ?array $body = null,
        ?RequestOptions $options = null,
        string $auth = Transport::AUTH_BEARER,
        ?string $contentType = null,
    ): HttpResponse {
        return $this->transport->sendRaw(
            method: $method,
            relativePath: $relativePath,
            query: $query,
            body: $body,
            options: $options,
            auth: $auth,
            contentType: $contentType,
        );
    }

    /**
     * Extract a BinaryFile from a standard gigstack file list/object payload containing base64 content.
     */
    protected function extractBase64File(
        mixed $payload,
        string $defaultFilename,
        string $defaultContentType,
        ?string $preferredType = null,
    ): BinaryFile {
        if (!is_array($payload)) {
            throw new ApiException('Unexpected response payload when downloading file from gigstack API.');
        }

        // Handle `{ files: [...] }` container (e.g. payroll receipts)
        $candidates = $payload;
        if (isset($payload['files']) && is_array($payload['files'])) {
            $candidates = $payload['files'];
        }

        // Single file object `{ content: "<base64>", filename?: "...", type?: "..." }`
        if (isset($candidates['content']) && is_string($candidates['content'])) {
            $filename = isset($candidates['filename']) && is_string($candidates['filename']) && $candidates['filename'] !== ''
                ? $candidates['filename']
                : $defaultFilename;
            $contentType = isset($candidates['content_type']) && is_string($candidates['content_type']) && $candidates['content_type'] !== ''
                ? $candidates['content_type']
                : (isset($candidates['type']) && is_string($candidates['type']) && $candidates['type'] !== ''
                    ? $candidates['type']
                    : $defaultContentType);

            return BinaryFile::fromBase64($candidates['content'], $filename, $contentType);
        }

        // List of file entries `[{ content, filename, type }]`
        if (array_is_list($candidates) && $candidates !== []) {
            $selected = null;
            if ($preferredType !== null) {
                $needle = strtolower($preferredType);
                foreach ($candidates as $entry) {
                    if (!is_array($entry)) {
                        continue;
                    }
                    $entryType = strtolower((string) ($entry['type'] ?? $entry['content_type'] ?? ''));
                    $entryName = strtolower((string) ($entry['filename'] ?? ''));
                    if (str_contains($entryType, $needle) || str_ends_with($entryName, '.' . $needle)) {
                        $selected = $entry;
                        break;
                    }
                }
            }

            if ($selected === null && is_array($candidates[0])) {
                $selected = $candidates[0];
            }

            if (is_array($selected) && isset($selected['content']) && is_string($selected['content'])) {
                $filename = isset($selected['filename']) && is_string($selected['filename']) && $selected['filename'] !== ''
                    ? $selected['filename']
                    : $defaultFilename;
                $contentType = isset($selected['content_type']) && is_string($selected['content_type']) && $selected['content_type'] !== ''
                    ? $selected['content_type']
                    : (isset($selected['type']) && is_string($selected['type']) && $selected['type'] !== ''
                        ? $selected['type']
                        : $defaultContentType);

                return BinaryFile::fromBase64($selected['content'], $filename, $contentType);
            }
        }

        throw new ApiException('File content not found in gigstack API response.');
    }

    protected function extractDispositionFilename(?string $header, string $fallback): string
    {
        if ($header === null || $header === '') {
            return $fallback;
        }
        if (preg_match('/filename="?([^";]+)"?/i', $header, $matches) === 1) {
            $name = trim($matches[1]);
            if ($name !== '') {
                return $name;
            }
        }
        return $fallback;
    }
}
