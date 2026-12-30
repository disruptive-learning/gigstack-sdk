<?php

declare(strict_types=1);

namespace Gigstack\Files;

use CURLStringFile;
use Gigstack\Exception\ValidationException;

final class FileUpload
{
    public readonly string $filename;
    public readonly string $content;
    public readonly string $contentType;

    public function __construct(
        string $filename,
        string $content,
        string $contentType = 'application/octet-stream',
    ) {
        $trimmed = trim($filename);
        if ($trimmed === '') {
            throw new ValidationException('FileUpload filename must not be empty.');
        }

        $this->filename = $trimmed;
        $this->content = $content;
        $this->contentType = trim($contentType) !== '' ? trim($contentType) : 'application/octet-stream';
    }

    public static function fromPath(string $path, ?string $filename = null, ?string $contentType = null): self
    {
        if (!is_file($path) || !is_readable($path)) {
            throw new ValidationException(sprintf('File is not readable: %s', $path));
        }

        $content = file_get_contents($path);
        if ($content === false) {
            throw new ValidationException(sprintf('Failed to read file: %s', $path));
        }

        $resolvedName = $filename ?? basename($path);
        $resolvedType = $contentType ?? self::guessContentType($resolvedName);

        return new self($resolvedName, $content, $resolvedType);
    }

    public function toCurlFile(): CURLStringFile
    {
        return new CURLStringFile($this->content, $this->filename, $this->contentType);
    }

    private static function guessContentType(string $filename): string
    {
        $ext = strtolower(pathinfo($filename, PATHINFO_EXTENSION));
        return match ($ext) {
            'pdf' => 'application/pdf',
            'xml' => 'application/xml',
            'png' => 'image/png',
            'jpg', 'jpeg' => 'image/jpeg',
            'webp' => 'image/webp',
            'svg' => 'image/svg+xml',
            'csv' => 'text/csv',
            'zip' => 'application/zip',
            'cer' => 'application/x-x509-ca-cert',
            'key' => 'application/octet-stream',
            'pfx', 'p12' => 'application/x-pkcs12',
            default => 'application/octet-stream',
        };
    }
}
