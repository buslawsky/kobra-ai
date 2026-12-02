<?php
declare(strict_types=1);
function readConfig(string $path): array {
    $text = file_get_contents($path);
    if ($text === false) throw new RuntimeException('Read failed');
    $data = json_decode($text, true, 512, JSON_THROW_ON_ERROR);
    if (!is_array($data)) throw new UnexpectedValueException('Expected object');
    return $data;
}
