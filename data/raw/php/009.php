<?php
declare(strict_types=1);
function duration(int $s): string {
    if ($s < 0) throw new InvalidArgumentException('Negative duration');
    return sprintf('%02d:%02d:%02d', intdiv($s,3600), intdiv($s%3600,60), $s%60);
}
echo duration(3671);
