<?php

declare(strict_types=1);

namespace Gigstack\Http;

use Gigstack\Exception\ConnectionException;
use Gigstack\Exception\TimeoutException;
use Gigstack\Files\FileUpload;

final class CurlHttpClient implements HttpClientInterface
{
    public function send(HttpRequest $request): HttpResponse
    {
        if ($request->url === '' || $request->method === '') {
            throw new ConnectionException('HTTP request URL and method must not be empty.');
        }

        $ch = curl_init();
        if ($ch === false) {
            throw new ConnectionException('Failed to initialize cURL handle.');
        }

        $responseHeaders = [];
        $timeoutMs = max(1, (int) round($request->timeout * 1000));
        $connectTimeoutMs = min(10000, $timeoutMs);

        $curlHeaders = [];
        foreach ($request->headers as $name => $value) {
            // For multipart requests, let libcurl generate the Content-Type header with boundary.
            if ($request->multipart !== null && strtolower($name) === 'content-type') {
                continue;
            }
            $curlHeaders[] = $name . ': ' . $value;
        }
        // Disable cURL's default "Expect: 100-continue" delay on large POST payloads.
        $curlHeaders[] = 'Expect:';

        $options = [
            CURLOPT_URL => $request->url,
            CURLOPT_CUSTOMREQUEST => $request->method,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HEADER => false,
            CURLOPT_FOLLOWLOCATION => false,
            CURLOPT_MAXREDIRS => 0,
            CURLOPT_TIMEOUT_MS => $timeoutMs,
            CURLOPT_CONNECTTIMEOUT_MS => $connectTimeoutMs,
            CURLOPT_HTTPHEADER => $curlHeaders,
            CURLOPT_SSL_VERIFYPEER => true,
            CURLOPT_SSL_VERIFYHOST => 2,
            CURLOPT_HEADERFUNCTION => static function (\CurlHandle $curl, string $headerLine) use (&$responseHeaders): int {
                $len = strlen($headerLine);
                $parts = explode(':', $headerLine, 2);
                if (count($parts) === 2) {
                    $name = trim($parts[0]);
                    $val = trim($parts[1]);
                    if ($name !== '') {
                        if (isset($responseHeaders[$name])) {
                            $responseHeaders[$name] .= ', ' . $val;
                        } else {
                            $responseHeaders[$name] = $val;
                        }
                    }
                }
                return $len;
            },
        ];

        if ($request->multipart !== null) {
            $postFields = [];
            foreach ($request->multipart as $fieldName => $fieldValue) {
                if ($fieldValue instanceof FileUpload) {
                    $postFields[$fieldName] = $fieldValue->toCurlFile();
                } else {
                    $postFields[$fieldName] = $fieldValue;
                }
            }
            $options[CURLOPT_POSTFIELDS] = $postFields;
        } elseif ($request->body !== null) {
            $options[CURLOPT_POSTFIELDS] = $request->body;
        }

        curl_setopt_array($ch, $options);

        $rawResponse = curl_exec($ch);
        $errno = curl_errno($ch);
        $error = curl_error($ch);
        $statusCode = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE);
        $requestSize = (int) curl_getinfo($ch, CURLINFO_REQUEST_SIZE);
        curl_close($ch);

        if ($rawResponse === false || $errno !== 0) {
            if ($errno === CURLE_OPERATION_TIMEDOUT) {
                $outcome = $requestSize > 0
                    ? TimeoutException::OUTCOME_UNKNOWN
                    : TimeoutException::OUTCOME_NOT_RECEIVED;
                throw new TimeoutException(
                    sprintf('gigstack API request timed out after %.1fs: %s', $request->timeout, $error),
                    $outcome,
                );
            }

            throw new ConnectionException(
                sprintf('gigstack API connection failed (cURL error %d): %s', $errno, $error),
                false,
            );
        }

        return new HttpResponse($statusCode, $responseHeaders, is_string($rawResponse) ? $rawResponse : '');
    }
}
