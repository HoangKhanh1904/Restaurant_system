<?php
header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');

try {
    // Get category filter from query
    $category = isset($_GET['category']) ? intval($_GET['category']) : 0;
    
    // DEBUG: Write to error log
    error_log("get_menu.php: category param = " . $category);
    
    // Call Flask API backend (use 'api' service name in Docker network)
    if ($category > 0) {
        $url = "http://api:5000/api/menu/items/category/$category";
    } else {
        $url = "http://api:5000/api/menu/items";
    }
    
    error_log("get_menu.php: calling URL = " . $url);
    
    // Use curl to call Flask API with longer timeout
    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, $url);
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_TIMEOUT, 10);
    curl_setopt($ch, CURLOPT_CONNECTTIMEOUT, 10);
    curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, false);
    curl_setopt($ch, CURLOPT_HTTPHEADER, [
        'Content-Type: application/json; charset=utf-8',
        'Accept: application/json'
    ]);
    
    $response = curl_exec($ch);
    $httpcode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $error = curl_error($ch);
    curl_close($ch);
    
    if ($httpcode === 200 && $response) {
        $data = json_decode($response, true);
        
        if (isset($data['items']) && is_array($data['items'])) {
            // Map Flask API response to frontend format
            $items = array_map(function($item) {
                // Use category_name from JOIN, fallback to category_id if not available
                $categoryDisplay = isset($item['category_name']) && $item['category_name'] 
                    ? $item['category_name'] 
                    : $item['category_id'];
                
                return [
                    'id' => $item['menu_item_id'],
                    'name' => $item['name'],
                    'price' => floatval($item['price']),
                    'image' => $item['image_url'],
                    'category' => $categoryDisplay  // Now shows category name instead of ID
                ];
            }, $data['items']);
            
            // Return in frontend format
            echo json_encode([
                'success' => true,
                'data' => $items
            ], JSON_UNESCAPED_UNICODE | JSON_PRETTY_PRINT);
            exit;
        }
    }
    
    // If we get here, something went wrong
    http_response_code(500);
    echo json_encode([
        'success' => false,
        'data' => [],
        'error' => 'Could not fetch menu items',
        'debug' => [
            'url' => $url,
            'httpcode' => $httpcode,
            'error' => $error
        ]
    ], JSON_UNESCAPED_UNICODE);
    
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode([
        'success' => false,
        'data' => [],
        'error' => $e->getMessage()
    ], JSON_UNESCAPED_UNICODE);
}
?>
    echo json_encode(array("message" => "Không tìm thấy món ăn nào."));
}
?>