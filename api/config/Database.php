<?php
class Database {
    // Thông tin này phải khớp với docker-compose.yml
    private $host = "db"; 
    private $db_name = "restaurant_db";
    private $username = "user";
    private $password = "user_password";
    public $conn;

    public function getConnection() {
        $this->conn = null;
        try {
            $this->conn = new PDO("mysql:host=" . $this->host . ";dbname=" . $this->db_name, $this->username, $this->password);
            $this->conn->exec("set names utf8");
        } catch(PDOException $exception) {
            echo "Lỗi kết nối Database: " . $exception->getMessage();
        }
        return $this->conn;
    }
}
?>