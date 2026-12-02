<?php
declare(strict_types=1);
function paginate(array $items, int $page, int $size): array {
    if ($page < 1 || $size < 1) throw new InvalidArgumentException('Positive page values required');
    return array_slice($items, ($page - 1) * $size, $size);
}
