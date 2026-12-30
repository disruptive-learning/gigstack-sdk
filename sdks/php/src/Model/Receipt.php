<?php

declare(strict_types=1);

namespace Gigstack\Model;

final class Receipt extends ApiObject
{
    public function id(): ?string
    {
        return $this->getString('id');
    }

    public function status(): ?string
    {
        return $this->getString('status');
    }

    public function total(): ?float
    {
        return $this->getFloat('total');
    }

    public function currency(): ?string
    {
        return $this->getString('currency');
    }
}
