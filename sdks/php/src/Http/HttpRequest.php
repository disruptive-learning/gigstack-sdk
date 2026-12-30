<?php

declare(strict_types=1);

namespace Gigstack\Http;

use Gigstack\Files\FileUpload;

final class HttpRequest
{
    public readonly string $method;
    public readonly string $url;
    /** @var array<string, string> */
    public readonly array $headers;
    public readonly ?string $body;
    /** @var array<string, FileUpload|string>|null */
    public readonly ?array $multipart;
    public readonly float $timeout;

    /**
     * @param array<string, string>                 $headers
     * @param array<string, FileUpload|string>|null $multipart
     */
    public function __construct(
        string $method,
        string $url,
        array $headers = [],
        ?string $body = null,
        ?array $multipart = null,
        float $timeout = 60.0,
    ) {
        $this->method = strtoupper($method);
        $this->url = $url;
        $this->headers = $headers;
        $this->body = $body;
        $this->multipart = $multipart;
        $this->timeout = $timeout;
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
