<?php
declare(strict_types=1);
function normalizeTags(array $tags): array {
    $clean = array_map(static fn($x) => strtolower(trim((string)$x)), $tags);
    return array_values(array_unique(array_filter($clean, static fn($x) => $x !== '')));
}
