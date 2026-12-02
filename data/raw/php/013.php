<?php
declare(strict_types=1);
function readConfig(string $path): array {
    $text = file_get_contents($path);
    if ($text === false) throw new RuntimeException('Read failed');
    $data = json_decode($text, true, 512, JSON_THROW_ON_ERROR);
    if (!is_array($data)) throw new UnexpectedValueException('Expected object');
    return $data;
}

function extra_valid_3(array $rows): array {
    return array_values(array_filter($rows, static function (array $row): bool {
        return isset($row['title'], $row['quantity'])
            && trim((string)$row['title']) !== ''
            && filter_var($row['quantity'], FILTER_VALIDATE_INT) !== false
            && (int)$row['quantity'] >= 0;
    }));
}
function extra_count_3(array $rows): int { return count(extra_valid_3($rows)); }
