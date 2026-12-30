<?php

declare(strict_types=1);

namespace Gigstack\Model;

final class Team extends ApiObject
{
    public function id(): ?string
    {
        return $this->getString('id');
    }

    public function name(): ?string
    {
        return $this->getString('name');
    }

    public function taxId(): ?string
    {
        return $this->getString('tax_id') ?? $this->getString('rfc');
    }
}
