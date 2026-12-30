<?php

declare(strict_types=1);

/**
 * Multipart file uploads and binary file downloads example.
 *
 * Usage:
 *   export GIGSTACK_API_KEY="your_api_key"
 *   php examples/files_and_downloads.php
 */

require_once __DIR__ . '/../vendor/autoload.php';

use Gigstack\Files\FileUpload;
use Gigstack\GigstackClient;

$client = new GigstackClient();

// Example 1: Upload a brand logo (multipart/form-data)
$logo = new FileUpload(
    filename: 'logo.png',
    content: file_get_contents('/path/to/logo.png') ?: '',
    contentType: 'image/png',
);
// $client->branding->uploadLogo('team_012345', ['file' => $logo]);

// Example 2: Upload SAT FIEL credentials (.cer + .key + password)
// $client->satBulkDownload->uploadFiel([
//     'cert' => FileUpload::fromPath('/path/to/fiel.cer'),
//     'key' => FileUpload::fromPath('/path/to/fiel.key'),
//     'password' => getenv('FIEL_PASSWORD') ?: '',
// ]);

// Example 3: Download payroll XML (raw application/xml) or SAT package ZIP
// $xml = $client->payroll->downloadXml('payroll_receipt_id');
// $xml->saveTo('/tmp/' . $xml->filename);
// $zip = $client->satBulkDownload->downloadPackageZip('package_id');
// $zip->saveTo('/tmp/' . $zip->filename);

echo 'Prepared file upload: ' . $logo->filename . ' (' . $logo->contentType . ')' . PHP_EOL;
