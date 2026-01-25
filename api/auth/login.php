<?php
header("Access-Control-Allow-Origin: *");
header("Content-Type: application/json; charset=UTF-8");
header("Access-Control-Allow-Methods: POST");

include_once '../config/Database.php';
include_once '../models/User.php';

$database = new Database();
$db = $database->getConnection();
$user = new User($db);

$data = json_decode(file_get_contents("php://input"));

$user->username = $data->username;
$user->password = $data->password;

if($user->login()) {
    http_response_code(200);
    echo json_encode(array(
        "message" => "Đăng nhập thành công.",
        "user_id" => $user->user_id,
        "full_name" => $user->full_name,
        "role" => $user->role
    ));
} else {
    http_response_code(401);
    echo json_encode(array("message" => "Sai tên đăng nhập hoặc mật khẩu."));
}
?>