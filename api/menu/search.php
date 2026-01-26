<?php
// 1. Headers chuẩn cho API
header("Access-Control-Allow-Origin: *");
header("Content-Type: application/json; charset=UTF-8");

// 2. Thông số kết nối Database
$host = "localhost";
$db_name = "project";
$username = "root";
$password = "";

try {
    $conn = new PDO("mysql:host=" . $host . ";dbname=" . $db_name, $username, $password);
    $conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);

    // 3. Lấy từ khóa từ URL
    // Sử dụng toán tử ?? để gán giá trị rỗng nếu không có keyword
    $keyword = isset($_GET['keyword']) ? $_GET['keyword'] : "";

    if (!empty($keyword)) {
        // 4. Chuẩn bị câu lệnh SQL với LIKE
        // Tìm kiếm keyword xuất hiện ở bất kỳ vị trí nào trong tên món ăn hoặc mô tả
        $query = "SELECT id, name, price, description, category 
                  FROM menu_items 
                  WHERE name LIKE :keyword OR description LIKE :keyword 
                  ORDER BY name ASC";

        $stmt = $conn->prepare($query);
        
        // 5. Ràng buộc tham số (Bind parameter) để chống SQL Injection
        $search_term = "%{$keyword}%";
        $stmt->bindParam(':keyword', $search_term);

        $stmt->execute();

        if ($stmt->rowCount() > 0) {
            $results = $stmt->fetchAll(PDO::FETCH_ASSOC);
            http_response_code(200);
            echo json_encode($results);
        } else {
            // Trường hợp không tìm thấy kết quả nào
            http_response_code(200);
            echo json_encode(array("message" => "Không tìm thấy món ăn nào phù hợp."));
        }
    } else {
        // Nếu người dùng không nhập keyword
        http_response_code(400);
        echo json_encode(array("message" => "Vui lòng cung cấp từ khóa tìm kiếm."));
    }

} catch(PDOException $e) {
    http_response_code(500);
    echo json_encode(array("message" => "Lỗi server: " . $e->getMessage()));
}

// Ví dụ logic kết hợp
$query = "SELECT * FROM menu_items WHERE name LIKE :keyword";
if ($sort == 'price_asc') {
    $query .= " ORDER BY price ASC";
} else if ($sort == 'popular') {
    $query .= " ORDER BY view_count DESC";
} else {
    $query .= " ORDER BY id DESC";
}

?>