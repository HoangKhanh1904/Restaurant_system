<?php
class Product {
    private $conn;
    private $table_name = "MenuItems";

    public function __construct($db) {
        $this->conn = $db;
    }

    public function read() {
        // Query lấy sản phẩm kèm tên danh mục
        $query = "SELECT p.menu_item_id, p.name, p.price, p.image_url, c.name as category_name 
                  FROM " . $this->table_name . " p 
                  LEFT JOIN Categories c ON p.category_id = c.category_id 
                  WHERE p.is_available = 1";
        
        $stmt = $this->conn->prepare($query);
        $stmt->execute();
        return $stmt;
    }
}
?>
