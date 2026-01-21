<?php
class Database {
    // Trong môi trường Docker, host phải là tên service của database (ở đây là 'db')
    private $host = "db"; 
    
    private $db_name = "restaurant_db";
    private $username = "root";
    
    // Mật khẩu root phải khớp với MYSQL_ROOT_PASSWORD trong docker-compose.yml
    private $password = "root"; 
    
    public $conn;

    public function getConnection() {
        $this->conn = null;
        try {
            $this->conn = new PDO("mysql:host=" . $this->host . ";dbname=" . $this->db_name, $this->username, $this->password);
            $this->conn->exec("set names utf8");
            // Bật chế độ báo lỗi Exception để dễ debug
            $this->conn->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
        } catch(PDOException $exception) {
            echo "Lỗi kết nối: " . $exception->getMessage();
        }
        return $this->conn;
    }
}
?>