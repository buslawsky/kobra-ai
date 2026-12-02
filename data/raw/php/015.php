<?php
declare(strict_types=1);
final class Stopwatch {
    private ?int $start = null;
    public function start(): void { $this->start = hrtime(true); }
    public function elapsed(): float {
        if ($this->start === null) throw new LogicException('Not started');
        return (hrtime(true) - $this->start) / 1e9;
    }
}

function extra_valid_5(array $rows): array {
    return array_values(array_filter($rows, static function (array $row): bool {
        return isset($row['title'], $row['quantity'])
            && trim((string)$row['title']) !== ''
            && filter_var($row['quantity'], FILTER_VALIDATE_INT) !== false
            && (int)$row['quantity'] >= 0;
    }));
}
function extra_count_5(array $rows): int { return count(extra_valid_5($rows)); }
