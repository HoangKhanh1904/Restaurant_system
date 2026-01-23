<?php
class Order {
    private $conn;
    private $table_name = "Orders";

    public function __construct($db) {
        $this->conn = $db;
    }

    public function create($user_id, $table_id, $total_amount, $items) {
        try {
            $this->conn->beginTransaction();

            // 1. Tạo đơn hàng
            $query = "INSERT INTO " . $this->table_name . " 
                      (user_id, table_id, total_amount, order_date, status) 
                      VALUES (:user_id, :table_id, :total_amount, NOW(), 'New Order')";
            
            $stmt = $this->conn->prepare($query);
            $stmt->bindParam(":user_id", $user_id);
            $stmt->bindParam(":table_id", $table_id);
            $stmt->bindParam(":total_amount", $total_amount);
            $stmt->execute();

            $order_id = $this->conn->lastInsertId();

            // 2. Tạo chi tiết đơn hàng
            $query_item = "INSERT INTO OrderItems 
                           (order_id, menu_item_id, quantity, unit_price) 
                           VALUES (:order_id, :menu_item_id, :quantity, :unit_price)";
            $stmt_item = $this->conn->prepare($query_item);

            foreach ($items as $item) {
                $stmt_item->bindParam(":order_id", $order_id);
                $stmt_item->bindParam(":menu_item_id", $item['id']);
                $stmt_item->bindParam(":quantity", $item['quantity']);
                $stmt_item->bindParam(":unit_price", $item['price']);
                $stmt_item->execute();
            }

            $this->conn->commit();
            return true;
        } catch (Exception $e) {
            $this->conn->rollBack();
            return false;
        }
    }
}
?>
