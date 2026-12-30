<?php

declare(strict_types=1);

namespace Gigstack\Model;

final class Webhook extends ApiObject
{
    public function id(): ?string
    {
        return $this->getString('id');
    }

    public function url(): ?string
    {
        return $this->getString('url');
    }

    public function version(): ?string
    {
        return $this->getString('version');
    }

    public function mode(): ?string
    {
        return $this->getString('mode');
    }

    public function active(): ?bool
    {
        return $this->getBool('active');
    }
}
