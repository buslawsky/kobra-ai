<?php
declare(strict_types=1);
function normalizeTags(array $tags): array {
    $clean = array_map(static fn($x) => strtolower(trim((string)$x)), $tags);
    return array_values(array_unique(array_filter($clean, static fn($x) => $x !== '')));
}

function extra_valid_2(array $rows): array {
    return array_values(array_filter($rows, static function (array $row): bool {
        return isset($row['title'], $row['quantity'])
            && trim((string)$row['title']) !== ''
            && filter_var($row['quantity'], FILTER_VALIDATE_INT) !== false
            && (int)$row['quantity'] >= 0;
    }));
}
function extra_count_2(array $rows): int { return count(extra_valid_2($rows)); }
