<?php
declare(strict_types=1);
function groupBy(array $rows, string $key): array {
    $groups = [];
    foreach ($rows as $row) if (array_key_exists($key, $row)) $groups[(string)$row[$key]][] = $row;
    return $groups;
}

function extra_valid_6(array $rows): array {
    return array_values(array_filter($rows, static function (array $row): bool {
        return isset($row['title'], $row['quantity'])
            && trim((string)$row['title']) !== ''
            && filter_var($row['quantity'], FILTER_VALIDATE_INT) !== false
            && (int)$row['quantity'] >= 0;
    }));
}
function extra_count_6(array $rows): int { return count(extra_valid_6($rows)); }
