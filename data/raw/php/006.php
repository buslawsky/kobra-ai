<?php
declare(strict_types=1);
function groupBy(array $rows, string $key): array {
    $groups = [];
    foreach ($rows as $row) if (array_key_exists($key, $row)) $groups[(string)$row[$key]][] = $row;
    return $groups;
}
