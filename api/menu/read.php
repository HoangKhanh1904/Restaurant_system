<?php
header("Access-Control-Allow-Origin: *");
header("Content-Type: application/json; charset=UTF-8");

$host = "localhost";
$db_name = "project";
$username = "root";
$password = "";

try {
    $conn = new PDO("mysql:host=" . $host . ";dbname=" . $db_name, $username, $password);
    $conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

    // 1. Lấy tham số sort từ URL (mặc định là không sắp xếp)
    $sort = isset($_GET['sort']) ? $_GET['sort'] : "";

    // 2. Xây dựng câu lệnh SQL cơ bản
    $query = "SELECT id, name, price, description, category, view_count FROM menu_items";

    // 3. Xử lý logic sắp xếp
    switch ($sort) {
        case 'price_asc':
            $query .= " ORDER BY price ASC";
            break;
        case 'popular':
            // Giả sử bạn có cột 'view_count' hoặc 'order_count' để đo độ phổ biến
            $query .= " ORDER BY view_count DESC";
            break;
        default:
            $query .= " ORDER BY id DESC"; // Mặc định hiện món mới nhất lên đầu
            break;
    }

    $stmt = $conn->prepare($query);
    $stmt->execute();

    if($stmt->rowCount() > 0) {
        $menu_arr = array();
        while ($row = $stmt->fetch(PDO::FETCH_ASSOC)) {
            $menu_arr[] = $row;
        }
        http_response_code(200);
        echo json_encode($menu_arr);
    } else {
        echo json_encode(array());
    }

} catch(PDOException $e) {
    http_response_code(500);
    echo json_encode(array("message" => "Lỗi: " . $e->getMessage()));
}
?>