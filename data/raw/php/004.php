<?php
declare(strict_types=1);
function subtotal(array $prices): float {
    $sum = 0;
    foreach ($prices as $p) {
        if (!is_numeric($p) || $p < 0) throw new InvalidArgumentException('Invalid price');
        $sum += (float)$p;
    }
    return $sum;
}
