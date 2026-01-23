<?php
header('Content-Type: application/json; charset=utf-8');

// Kiểm tra request method
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'message' => 'Method Not Allowed']);
    exit;
}

// Kiểm tra file được upload
if (!isset($_FILES['image']) || $_FILES['image']['error'] !== UPLOAD_ERR_OK) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Không có file upload hoặc lỗi upload']);
    exit;
}

// Kiểm tra menu_item_id
if (!isset($_POST['menu_item_id'])) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Cần menu_item_id']);
    exit;
}

$menu_item_id = intval($_POST['menu_item_id']);
$file = $_FILES['image'];

// Kiểm tra loại file
$allowed_types = ['image/jpeg', 'image/png', 'image/gif', 'image/webp'];
if (!in_array($file['type'], $allowed_types)) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'Chỉ cho phép upload ảnh (JPG, PNG, GIF, WebP)']);
    exit;
}

// Kiểm tra kích thước file (max 5MB)
$max_size = 5 * 1024 * 1024;
if ($file['size'] > $max_size) {
    http_response_code(400);
    echo json_encode(['success' => false, 'message' => 'File quá lớn (max 5MB)']);
    exit;
}

// Tạo thư mục nếu chưa có
$upload_dir = __DIR__ . '/images';
if (!is_dir($upload_dir)) {
    mkdir($upload_dir, 0755, true);
}

// Tạo tên file
$ext = pathinfo($file['name'], PATHINFO_EXTENSION);
$filename = 'dish_' . $menu_item_id . '_' . time() . '.' . strtolower($ext);
$filepath = $upload_dir . '/' . $filename;

// Upload file
if (!move_uploaded_file($file['tmp_name'], $filepath)) {
    http_response_code(500);
    echo json_encode(['success' => false, 'message' => 'Lỗi khi lưu file']);
    exit;
}

// Cập nhật database
try {
    require_once 'api/database.php';
    $db = new Database();
    
    $image_url = 'images/' . $filename;
    $query = "UPDATE MenuItems SET image_url = %s WHERE menu_item_id = %d";
    $db->execute_query($query, [$image_url, $menu_item_id]);
    
    echo json_encode([
        'success' => true,
        'message' => 'Upload ảnh thành công',
        'image_url' => $image_url,
        'filename' => $filename
    ]);
} catch (Exception $e) {
    // Xóa file nếu update database thất bại
    unlink($filepath);
    http_response_code(500);
    echo json_encode(['success' => false, 'message' => 'Lỗi cập nhật database: ' . $e->getMessage()]);
}
