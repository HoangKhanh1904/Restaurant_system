<?php
class User {
    private $conn;
    private $table_name = "users";

    public $user_id;
    public $username;
    public $password;
    public $full_name;
    public $phone_number;
    public $role;

    public function __construct($db) {
        $this->conn = $db;
    }

    // SCRUM-22 & 25: Hàm đăng ký
    public function register() {
        $query = "INSERT INTO " . $this->table_name . "
                  SET username=:username, password=:password, full_name=:full_name, 
                      phone_number=:phone_number, role=:role";

        $stmt = $this->conn->prepare($query);

        // Clean data
        $this->username = htmlspecialchars(strip_tags($this->username));
        $this->full_name = htmlspecialchars(strip_tags($this->full_name));
        $this->phone_number = htmlspecialchars(strip_tags($this->phone_number));
        $this->role = 'Customer'; // Mặc định là khách hàng

        // SCRUM-23: Mã hóa mật khẩu (Quan trọng!)
        $password_hash = password_hash($this->password, PASSWORD_BCRYPT);

        $stmt->bindParam(":username", $this->username);
        $stmt->bindParam(":password", $password_hash);
        $stmt->bindParam(":full_name", $this->full_name);
        $stmt->bindParam(":phone_number", $this->phone_number);
        $stmt->bindParam(":role", $this->role);

        if($stmt->execute()) {
            return true;
        }
        return false;
    }

    // SCRUM-22 & 24: Hàm đăng nhập
    public function login() {
        $query = "SELECT user_id, username, password, full_name, role 
                  FROM " . $this->table_name . " 
                  WHERE username = ? LIMIT 0,1";

        $stmt = $this->conn->prepare($query);
        $stmt->bindParam(1, $this->username);
        $stmt->execute();

        if($stmt->rowCount() > 0) {
            $row = $stmt->fetch(PDO::FETCH_ASSOC);
            // Kiểm tra mật khẩu hash
            if(password_verify($this->password, $row['password'])) {
                $this->user_id = $row['user_id'];
                $this->full_name = $row['full_name'];
                $this->role = $row['role'];
                return true;
            }
        }
        return false;
    }

    // Kiểm tra user tồn tại
    public function userExists() {
        $query = "SELECT user_id FROM " . $this->table_name . " WHERE username = ? LIMIT 0,1";
        $stmt = $this->conn->prepare($query);
        $stmt->bindParam(1, $this->username);
        $stmt->execute();
        return $stmt->rowCount() > 0;
    }
}
?>