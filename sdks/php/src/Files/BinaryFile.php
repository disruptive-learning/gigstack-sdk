<?php

declare(strict_types=1);

namespace Gigstack\Files;

use Gigstack\Exception\ApiException;
use Gigstack\Exception\ValidationException;

final class BinaryFile
{
    public readonly string $data;
    public readonly string $filename;
    public readonly string $contentType;

    public function __construct(
        string $data,
        string $filename,
        string $contentType = 'application/octet-stream',
    ) {
        $this->data = $data;
        $this->filename = $filename;
        $this->contentType = $contentType;
    }

    public static function fromBase64(
        string $base64Content,
        string $filename,
        string $contentType = 'application/octet-stream',
    ): self {
        $cleaned = preg_replace('/^data:[^;]+;base64,/i', '', trim($base64Content)) ?? trim($base64Content);
        $decoded = base64_decode($cleaned, true);
        if ($decoded === false) {
            throw new ApiException('Failed to decode base64 file content returned by gigstack API.');
        }

        return new self($decoded, $filename, $contentType);
    }

    public function size(): int
    {
        return strlen($this->data);
    }

    public function saveTo(string $path): int
    {
        if (trim($path) === '') {
            throw new ValidationException('Target file path must not be empty.');
        }

        $bytes = file_put_contents($path, $this->data);
        if ($bytes === false) {
            throw new ApiException(sprintf('Failed to write binary file to %s', $path));
        }

        return $bytes;
    }
}
