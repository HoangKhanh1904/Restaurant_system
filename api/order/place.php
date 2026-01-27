<?php
header("Access-Control-Allow-Origin: *");
header("Content-Type: application/json; charset=UTF-8");
header("Access-Control-Allow-Methods: POST");

include_once '../config/Database.php';
include_once '../models/Order.php';

$database = new Database();
$db = $database->getConnection();

$order = new Order($db);
$data = json_decode(file_get_contents("php://input"));

if (!empty($data->items)) {
    $order->user_id = $data->user_id ?? null; // Có thể null
    $order->items = $data->items; // Danh sách món gửi từ JS

    if ($order->create()) {
        http_response_code(201);
        echo json_encode(array("message" => "Đặt hàng thành công.", "order_id" => $order->order_id));
    } else {
        http_response_code(503);
        echo json_encode(array("message" => "Không thể tạo đơn hàng."));
    }
} else {
    http_response_code(400);
    echo json_encode(array("message" => "Giỏ hàng trống."));
}
?>