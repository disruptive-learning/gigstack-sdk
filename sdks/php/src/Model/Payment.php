<?php

declare(strict_types=1);

namespace Gigstack\Model;

final class Payment extends ApiObject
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
        return $this->getFloat('total') ?? $this->getFloat('amount');
    }

    public function currency(): ?string
    {
        return $this->getString('currency');
    }

    public function livemode(): ?bool
    {
        return $this->getBool('livemode');
    }
}
