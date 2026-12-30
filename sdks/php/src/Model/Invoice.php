<?php

declare(strict_types=1);

namespace Gigstack\Model;

final class Invoice extends ApiObject
{
    public function id(): ?string
    {
        return $this->getString('id');
    }

    public function uuid(): ?string
    {
        return $this->getString('uuid');
    }

    public function status(): ?string
    {
        return $this->getString('status');
    }

    public function type(): ?string
    {
        return $this->getString('type');
    }

    public function total(): ?float
    {
        return $this->getFloat('total');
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
