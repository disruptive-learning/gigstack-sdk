<?php

declare(strict_types=1);

namespace Gigstack\Model;

final class Client extends ApiObject
{
    public function id(): ?string
    {
        return $this->getString('id');
    }

    public function name(): ?string
    {
        return $this->getString('name');
    }

    public function email(): ?string
    {
        return $this->getString('email');
    }

    public function taxId(): ?string
    {
        return $this->getString('tax_id') ?? $this->getString('rfc');
    }

    public function taxSystem(): ?string
    {
        return $this->getString('tax_system');
    }
}
