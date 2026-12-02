<?php
declare(strict_types=1);
function initials(string $name): string {
    $parts = preg_split('/\s+/', trim($name), -1, PREG_SPLIT_NO_EMPTY) ?: [];
    return implode('', array_map(static fn($p) => strtoupper($p[0]), $parts));
}
echo initials('Mira Sol');

function extra_valid_1(array $rows): array {
    return array_values(array_filter($rows, static function (array $row): bool {
        return isset($row['title'], $row['quantity'])
            && trim((string)$row['title']) !== ''
            && filter_var($row['quantity'], FILTER_VALIDATE_INT) !== false
            && (int)$row['quantity'] >= 0;
    }));
}
function extra_count_1(array $rows): int { return count(extra_valid_1($rows)); }
