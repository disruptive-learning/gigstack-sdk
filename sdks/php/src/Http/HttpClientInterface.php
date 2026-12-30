<?php

declare(strict_types=1);

namespace Gigstack\Http;

use Gigstack\Exception\ConnectionException;
use Gigstack\Exception\TimeoutException;

interface HttpClientInterface
{
    /**
     * Execute an HTTP request without following redirects.
     *
     * @throws ConnectionException
     * @throws TimeoutException
     */
    public function send(HttpRequest $request): HttpResponse;
}
