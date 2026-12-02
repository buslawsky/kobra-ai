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

function extra_valid_4(array $rows): array {
    return array_values(array_filter($rows, static function (array $row): bool {
        return isset($row['title'], $row['quantity'])
            && trim((string)$row['title']) !== ''
            && filter_var($row['quantity'], FILTER_VALIDATE_INT) !== false
            && (int)$row['quantity'] >= 0;
    }));
}
function extra_count_4(array $rows): int { return count(extra_valid_4($rows)); }
