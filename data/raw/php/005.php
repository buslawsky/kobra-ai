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
