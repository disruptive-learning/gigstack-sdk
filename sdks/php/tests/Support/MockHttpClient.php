<?php

declare(strict_types=1);

namespace Gigstack\Tests\Support;

use Closure;
use Gigstack\Http\HttpClientInterface;
use Gigstack\Http\HttpRequest;
use Gigstack\Http\HttpResponse;
use RuntimeException;
use Throwable;

final class MockHttpClient implements HttpClientInterface
{
    /** @var list<HttpRequest> */
    public array $requests = [];

    /** @var list<HttpResponse|Throwable> */
    private array $queue = [];

    /** @var (Closure(HttpRequest): HttpResponse)|null */
    private ?Closure $handler = null;

    /**
     * @param list<HttpResponse|Throwable>            $queue
     * @param (callable(HttpRequest): HttpResponse)|null $handler
     */
    public function __construct(array $queue = [], ?callable $handler = null)
    {
        $this->queue = $queue;
        $this->handler = $handler !== null ? Closure::fromCallable($handler) : null;
    }

    public function enqueue(HttpResponse|Throwable $item): void
    {
        $this->queue[] = $item;
    }

    public function setHandler(callable $handler): void
    {
        $this->handler = Closure::fromCallable($handler);
    }

    public function lastRequest(): ?HttpRequest
    {
        if ($this->requests === []) {
            return null;
        }
        return $this->requests[count($this->requests) - 1];
    }

    public function reset(): void
    {
        $this->requests = [];
        $this->queue = [];
    }

    public function send(HttpRequest $request): HttpResponse
    {
        $this->requests[] = $request;

        if ($this->queue !== []) {
            $next = array_shift($this->queue);
            if ($next instanceof Throwable) {
                throw $next;
            }
            return $next;
        }

        if ($this->handler !== null) {
            return ($this->handler)($request);
        }

        throw new RuntimeException(sprintf('MockHttpClient has no queued response or handler for %s %s', $request->method, $request->url));
    }
}
