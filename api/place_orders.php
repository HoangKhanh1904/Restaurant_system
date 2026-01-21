<?php
header("Access-Control-Allow-Origin: *");
header("Content-Type: application/json; charset=UTF-8");
header("Access-Control-Allow-Methods: POST");

include_once 'config.php';
include_once 'models/Order.php';

$database = new Database();
$db = $database->getConnection();
$order = new Order($db);

$data = json_decode(file_get_contents("php://input"));

if(
    !empty($data->user_id) &&
    !empty($data->table_id) &&
    !empty($data->total) &&
    !empty($data->items)
){
    $items_array = json_decode(json_encode($data->items), true);
    if($order->create($data->user_id, $data->table_id, $data->total, $items_array)){
        http_response_code(201);
        echo json_encode(array("message" => "Đặt món thành công!"));
    } else{
        http_response_code(503);
        echo json_encode(array("message" => "Lỗi server, không thể đặt món."));
    }
} else {
    http_response_code(400);
    echo json_encode(array("message" => "Dữ liệu gửi lên không hợp lệ."));
}
?>