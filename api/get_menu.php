<?php
header("Access-Control-Allow-Origin: *");
header("Content-Type: application/json; charset=UTF-8");

include_once 'config.php';
include_once 'models/Product.php';

$database = new Database();
$db = $database->getConnection();
$product = new Product($db);
$stmt = $product->read();
$num = $stmt->rowCount();

if($num > 0) {
    $products_arr = array();
    $products_arr["data"] = array();

    while ($row = $stmt->fetch(PDO::FETCH_ASSOC)) {
        extract($row);
        $product_item = array(
            "id" => $menu_item_id,
            "name" => $name,
            "price" => $price,
            "image" => $image_url,
            "category" => $category_name
        );
        array_push($products_arr["data"], $product_item);
    }
    echo json_encode($products_arr);
} else {
    echo json_encode(array("message" => "Không tìm thấy món ăn nào."));
}
?>