<?php

declare(strict_types=1);

namespace Gigstack;

final class Version
{
    public const VERSION = '0.1.0';
    public const USER_AGENT = 'gigstack-sdk-php/' . self::VERSION;
    public const DEFAULT_BASE_URL = 'https://api.gigstack.io/v2';
}
