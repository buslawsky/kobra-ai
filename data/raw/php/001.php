<?php
declare(strict_types=1);
function initials(string $name): string {
    $parts = preg_split('/\s+/', trim($name), -1, PREG_SPLIT_NO_EMPTY) ?: [];
    return implode('', array_map(static fn($p) => strtoupper($p[0]), $parts));
}
echo initials('Mira Sol');
