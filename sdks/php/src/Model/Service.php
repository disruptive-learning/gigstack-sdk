<?php

declare(strict_types=1);

namespace Gigstack\Model;

final class Service extends ApiObject
{
    public function id(): ?string
    {
        return $this->getString('id');
    }

    public function description(): ?string
    {
        return $this->getString('description');
    }

    public function productKey(): ?string
    {
        return $this->getString('product_key');
    }

    public function price(): ?float
    {
        return $this->getFloat('price');
    }
}
