<?php

declare(strict_types=1);

namespace Gigstack\Http;

final class HttpResponse
{
    public readonly int $statusCode;
    /** @var array<string, string> */
    public readonly array $headers;
    public readonly string $body;

    /**
     * @param array<string, string> $headers
     */
    public function __construct(
        int $statusCode,
        array $headers = [],
        string $body = '',
    ) {
        $this->statusCode = $statusCode;
        $this->headers = $headers;
        $this->body = $body;
    }

    public function getHeader(string $name): ?string
    {
        $needle = strtolower($name);
        foreach ($this->headers as $k => $v) {
            if (strtolower($k) === $needle) {
                return $v;
            }
        }
        return null;
    }
}
