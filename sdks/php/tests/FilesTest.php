<?php

declare(strict_types=1);

namespace Gigstack\Tests;

use Gigstack\Exception\ApiException;
use Gigstack\Exception\ValidationException;
use Gigstack\Files\BinaryFile;
use Gigstack\Files\FileUpload;
use Gigstack\GigstackClient;
use Gigstack\Http\HttpResponse;
use Gigstack\Tests\Support\MockHttpClient;
use PHPUnit\Framework\TestCase;

final class FilesTest extends TestCase
{
    public function testInvoiceAndRetentionBinaryDownloads(): void
    {
        $pdfBytes = "%PDF-1.4\nfake-pdf-content";
        $xmlBytes = '<?xml version="1.0"?><cfdi:Comprobante/>';

        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'message' => 'ok',
                'data' => [
                    ['content' => base64_encode($pdfBytes), 'filename' => 'INV-001.pdf', 'type' => 'application/pdf'],
                ],
            ], JSON_THROW_ON_ERROR)),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'message' => 'ok',
                'data' => [
                    ['content' => base64_encode($xmlBytes), 'filename' => 'INV-001.xml', 'type' => 'application/xml'],
                ],
            ], JSON_THROW_ON_ERROR)),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'message' => 'ok',
                'data' => ['pdf_url' => 'https://storage.example/signed.pdf', 'xml_url' => 'https://storage.example/signed.xml'],
            ], JSON_THROW_ON_ERROR)),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [
                    ['content' => base64_encode($pdfBytes), 'filename' => 'RET-001.pdf', 'type' => 'application/pdf'],
                ],
            ], JSON_THROW_ON_ERROR)),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [
                    ['content' => base64_encode($xmlBytes), 'filename' => 'RET-001.xml', 'type' => 'application/xml'],
                ],
            ], JSON_THROW_ON_ERROR)),
        ]);

        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);

        $invPdf = $client->invoices->downloadPdf('inv_1');
        self::assertSame($pdfBytes, $invPdf->data);
        self::assertSame('INV-001.pdf', $invPdf->filename);
        self::assertSame('application/pdf', $invPdf->contentType);
        self::assertStringContainsString('file_type=pdf', $mock->requests[0]->url);

        $invXml = $client->invoices->downloadXml('inv_1');
        self::assertSame($xmlBytes, $invXml->data);
        self::assertSame('INV-001.xml', $invXml->filename);
        self::assertStringContainsString('file_type=xml', $mock->requests[1]->url);

        $urls = $client->invoices->getDownloadUrls('inv_1');
        self::assertIsArray($urls);
        self::assertSame('https://storage.example/signed.pdf', $urls['pdf_url'] ?? null);
        self::assertStringContainsString('delivery=download', $mock->requests[2]->url);

        $retPdf = $client->retentions->downloadPdf('ret_1');
        self::assertSame($pdfBytes, $retPdf->data);
        self::assertSame('RET-001.pdf', $retPdf->filename);

        $retXml = $client->retentions->downloadXml('ret_1');
        self::assertSame($xmlBytes, $retXml->data);
        self::assertSame('RET-001.xml', $retXml->filename);
    }

    public function testPayrollDownloadXmlSupportsBothRawXmlAndBase64Json(): void
    {
        $xmlBytes = '<?xml version="1.0" encoding="UTF-8"?><cfdi:Comprobante Version="4.0"/>';

        $mock = new MockHttpClient([
            new HttpResponse(200, [
                'Content-Type' => 'application/xml',
                'Content-Disposition' => 'attachment; filename="nomina-123.xml"',
            ], $xmlBytes),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [
                    'files' => [
                        ['content' => base64_encode($xmlBytes), 'filename' => 'nomina-456.xml', 'type' => 'application/xml'],
                    ],
                ],
            ], JSON_THROW_ON_ERROR)),
        ]);

        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);

        $rawFile = $client->payroll->downloadXml('pay_1');
        self::assertSame($xmlBytes, $rawFile->data);
        self::assertSame('nomina-123.xml', $rawFile->filename);
        self::assertSame('application/xml', $rawFile->contentType);
        self::assertStringContainsString('format=raw', $mock->requests[0]->url);

        $jsonFile = $client->payroll->downloadXml('pay_2');
        self::assertSame($xmlBytes, $jsonFile->data);
        self::assertSame('nomina-456.xml', $jsonFile->filename);
    }

    public function testSatBulkDownloadPackageZipAndSatPdf(): void
    {
        $zipBytes = "PK\x03\x04fake-zip-bytes";
        $pdfBytes = "%PDF-1.4\nsat-pdf";

        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'success' => true,
                'data' => [
                    'content' => base64_encode($zipBytes),
                    'content_type' => 'application/zip',
                    'filename' => 'pkg_1.zip',
                ],
            ], JSON_THROW_ON_ERROR)),
            new HttpResponse(200, ['Content-Type' => 'application/json'], json_encode([
                'pdf' => base64_encode($pdfBytes),
            ], JSON_THROW_ON_ERROR)),
        ]);

        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);

        $zip = $client->satBulkDownload->downloadPackageZip('pkg_1');
        self::assertSame($zipBytes, $zip->data);
        self::assertSame('pkg_1.zip', $zip->filename);
        self::assertSame('application/zip', $zip->contentType);

        $pdf = $client->satBulkDownload->downloadSatPdf('12345678-1234-1234-1234-1234567890ab');
        self::assertSame($pdfBytes, $pdf->data);
        self::assertSame('12345678-1234-1234-1234-1234567890ab.pdf', $pdf->filename);
    }

    public function testMultipartUploadsAndFileUploadHelpers(): void
    {
        $mock = new MockHttpClient([
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"success":true,"data":{"brand":{"logo_url":"https://cdn/logo.png"}}}'),
            new HttpResponse(200, ['Content-Type' => 'application/json'], '{"success":true,"data":{"connected":true}}'),
        ]);

        $client = new GigstackClient(apiKey: 'test_key', maxRetries: 0, httpClient: $mock);

        $logo = new FileUpload('logo.png', 'PNGDATA', 'image/png');
        $curlFile = $logo->toCurlFile();
        self::assertSame('logo.png', $curlFile->postname);
        self::assertSame('image/png', $curlFile->mime);

        $client->branding->uploadLogo('team_1', ['file' => $logo]);
        self::assertNotNull($mock->requests[0]->multipart);
        self::assertSame($logo, $mock->requests[0]->multipart['file'] ?? null);

        $cert = new FileUpload('fiel.cer', 'CERTBYTES', 'application/x-x509-ca-cert');
        $key = new FileUpload('fiel.key', 'KEYBYTES', 'application/octet-stream');
        $client->satBulkDownload->uploadFiel([
            'cert' => $cert,
            'key' => $key,
            'password' => 'secret123',
        ]);
        self::assertNotNull($mock->requests[1]->multipart);
        self::assertSame('secret123', $mock->requests[1]->multipart['password'] ?? null);
    }

    public function testBinaryFileSaveToAndFromPathRoundTrip(): void
    {
        $tmp = tempnam(sys_get_temp_dir(), 'gigstack_php_test_');
        self::assertIsString($tmp);

        try {
            $bin = BinaryFile::fromBase64('data:application/pdf;base64,' . base64_encode('hello-pdf'), 'doc.pdf', 'application/pdf');
            self::assertSame(9, $bin->size());
            $written = $bin->saveTo($tmp);
            self::assertSame(9, $written);

            $upload = FileUpload::fromPath($tmp, 'doc.pdf');
            self::assertSame('hello-pdf', $upload->content);
            self::assertSame('application/pdf', $upload->contentType);
        } finally {
            @unlink($tmp);
        }
    }

    public function testInvalidFileUploadAndInvalidBase64Throw(): void
    {
        try {
            new FileUpload('   ', 'data');
            self::fail('Expected ValidationException on empty filename');
        } catch (ValidationException $e) {
            self::assertNotSame('', $e->getMessage());
        }

        $this->expectException(ApiException::class);
        BinaryFile::fromBase64('not valid base64 !!!', 'bad.bin');
    }
}
