<?php
declare(strict_types=1);
$catalog=[['id'=>101,'name'=>'Grid notebook','category'=>'stationery','price'=>6.5],['id'=>102,'name'=>'Desk lamp','category'=>'home','price'=>34.0],['id'=>103,'name'=>'Canvas bag','category'=>'home','price'=>18.0]];
function findProducts(array $items,string $query,float $maxPrice):array{
 $term=strtolower(trim($query));
 return array_values(array_filter($items,static function(array $item)use($term,$maxPrice):bool{$match=$term===''||str_contains(strtolower($item['name']),$term);return $match&&$item['price']<=$maxPrice;}));
}
function sendJson(array $data,int $status=200):never{http_response_code($status);header('Content-Type: application/json; charset=utf-8');echo json_encode($data,JSON_PRETTY_PRINT|JSON_THROW_ON_ERROR);exit;}
$query=filter_input(INPUT_GET,'q',FILTER_UNSAFE_RAW)??'';$max=filter_input(INPUT_GET,'max_price',FILTER_VALIDATE_FLOAT);
if($max===false)sendJson(['error'=>'max_price must be numeric'],400);
sendJson(['items'=>findProducts($catalog,$query,$max??1000.0)]);
