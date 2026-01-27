<?php
class Order {
    private $conn;
    private $table_name = "orders";

    public $order_id;
    public $user_id;
    public $total_amount;
    public $status;
    public $items; // Mảng chứa danh sách món: [{product_id, quantity}]

    public function __construct($db) {
        $this->conn = $db;
    }

    // SCRUM-38: Tính tổng tiền phía Server (Bảo mật)
    public function calculateTotal() {
        $total = 0;
        foreach ($this->items as $index => $item) {
            // Lấy giá thực tế từ Database (Không tin giá từ Frontend gửi lên)
            $query = "SELECT price FROM menu_items WHERE id = ? LIMIT 0,1";
            $stmt = $this->conn->prepare($query);
            $stmt->bindParam(1, $item->product_id);
            $stmt->execute();
            
            if ($row = $stmt->fetch(PDO::FETCH_ASSOC)) {
                $price = $row['price'];
                $qty = $item->quantity;
                $total += $price * $qty;
                
                // Lưu lại giá vào object để dùng lúc insert
                $this->items[$index]->real_price = $price; 
            }
        }
        return $total;
    }

    // SCRUM-39: Tạo đơn hàng và chi tiết đơn
    public function create() {
        // 1. Tính tổng tiền trước
        $this->total_amount = $this->calculateTotal();

        // 2. Insert vào bảng Orders
        $query = "INSERT INTO " . $this->table_name . " SET user_id=:uid, total_amount=:total, status='Pending'";
        $stmt = $this->conn->prepare($query);

        $stmt->bindParam(":uid", $this->user_id);
        $stmt->bindParam(":total", $this->total_amount);

        if ($stmt->execute()) {
            $this->order_id = $this->conn->lastInsertId();

            // 3. Insert vào bảng Order_Items
            foreach ($this->items as $item) {
                $q2 = "INSERT INTO order_items SET order_id=:oid, product_id=:pid, quantity=:qty, price=:price";
                $stmt2 = $this->conn->prepare($q2);
                $stmt2->bindParam(":oid", $this->order_id);
                $stmt2->bindParam(":pid", $item->product_id);
                $stmt2->bindParam(":qty", $item->quantity);
                $stmt2->bindParam(":price", $item->real_price); // Dùng giá server tính
                $stmt2->execute();
            }
            return true;
        }
        return false;
    }
}
?>