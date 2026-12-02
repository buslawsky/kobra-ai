<?php
declare(strict_types=1);
function averageRating(array $ratings): ?float {
    if (!$ratings) return null;
    foreach ($ratings as $r) if (!is_numeric($r) || $r < 1 || $r > 5) throw new InvalidArgumentException('Rating range is 1 to 5');
    return array_sum($ratings) / count($ratings);
}
