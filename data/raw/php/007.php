<?php
declare(strict_types=1);
function safeLocalPath(string $base, string $name): string {
    if ($name === '' || basename($name) !== $name) throw new InvalidArgumentException('Use a file name only');
    return rtrim($base, DIRECTORY_SEPARATOR) . DIRECTORY_SEPARATOR . $name;
}
