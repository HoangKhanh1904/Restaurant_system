SET NAMES utf8mb4;
SET CHARACTER SET utf8mb4;
SET SESSION character_set_client = utf8mb4;
SET SESSION character_set_connection = utf8mb4;
SET SESSION character_set_results = utf8mb4;

-- ============================================
-- DROP TABLES
-- ============================================
SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS CartItems;
DROP TABLE IF EXISTS Carts;
DROP TABLE IF EXISTS Ratings;
DROP TABLE IF EXISTS Reservations;
DROP TABLE IF EXISTS Payments;
DROP TABLE IF EXISTS Invoices;
DROP TABLE IF EXISTS OrderItems;
DROP TABLE IF EXISTS Orders;
DROP TABLE IF EXISTS Promotions;
DROP TABLE IF EXISTS Tables;
DROP TABLE IF EXISTS MenuItems;
DROP TABLE IF EXISTS Categories;
DROP TABLE IF EXISTS Users;
SET FOREIGN_KEY_CHECKS = 1;

-- ============================================
-- CREATE TABLES WITH CHARSET UTF-8
-- ============================================

CREATE TABLE Users (
  user_id INT PRIMARY KEY,
  username VARCHAR(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  password VARCHAR(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  full_name VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  role ENUM('Manager', 'Employee', 'Customer') CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  loyalty_points INT
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE Categories (
  category_id INT PRIMARY KEY,
  name VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  description TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE MenuItems (
  menu_item_id INT PRIMARY KEY,
  name VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  price DECIMAL(10,2),
  image_url VARCHAR(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  is_available BOOLEAN,
  category_id INT,
  FOREIGN KEY (category_id) REFERENCES Categories(category_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE Tables (
  table_id INT PRIMARY KEY,
  table_number VARCHAR(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  capacity INT,
  status VARCHAR(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE Promotions (
  promotion_id INT PRIMARY KEY,
  name VARCHAR(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  discount_value DECIMAL(10,2),
  start_date DATETIME,
  end_date DATETIME
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE Orders (
  order_id INT PRIMARY KEY,
  order_date DATETIME,
  total_amount DECIMAL(10,2),
  status VARCHAR(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  user_id INT,
  table_id INT,
  promotion_id INT,
  FOREIGN KEY (user_id) REFERENCES Users(user_id),
  FOREIGN KEY (table_id) REFERENCES Tables(table_id),
  FOREIGN KEY (promotion_id) REFERENCES Promotions(promotion_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE OrderItems (
  order_item_id INT PRIMARY KEY,
  quantity INT,
  unit_price DECIMAL(10,2),
  note VARCHAR(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  order_id INT,
  menu_item_id INT,
  FOREIGN KEY (order_id) REFERENCES Orders(order_id),
  FOREIGN KEY (menu_item_id) REFERENCES MenuItems(menu_item_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE Payments (
  payment_id INT PRIMARY KEY,
  amount DECIMAL(10,2),
  payment_date DATETIME,
  method VARCHAR(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  status VARCHAR(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  order_id INT UNIQUE,
  FOREIGN KEY (order_id) REFERENCES Orders(order_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE Invoices (
  invoice_id INT PRIMARY KEY,
  issue_date DATETIME,
  subtotal DECIMAL(10,2),
  service_charge DECIMAL(10,2),
  tax DECIMAL(10,2),
  total_amount DECIMAL(10,2),
  order_id INT,
  FOREIGN KEY (order_id) REFERENCES Orders(order_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE Ratings (
  rating_id INT PRIMARY KEY,
  food_rating INT,
  service_rating INT,
  comment TEXT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  created_at DATETIME,
  order_id INT UNIQUE,
  FOREIGN KEY (order_id) REFERENCES Orders(order_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE Reservations (
  reservation_id INT PRIMARY KEY,
  reservation_time DATETIME,
  guest_count INT,
  status VARCHAR(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci,
  user_id INT,
  table_id INT,
  FOREIGN KEY (user_id) REFERENCES Users(user_id),
  FOREIGN KEY (table_id) REFERENCES Tables(table_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE Carts (
  cart_id INT PRIMARY KEY,
  user_id INT UNIQUE,
  created_date DATETIME,
  FOREIGN KEY (user_id) REFERENCES Users(user_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE CartItems (
  cart_item_id INT PRIMARY KEY,
  quantity INT,
  cart_id INT,
  menu_item_id INT,
  FOREIGN KEY (cart_id) REFERENCES Carts(cart_id),
  FOREIGN KEY (menu_item_id) REFERENCES MenuItems(menu_item_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- ============================================
-- INSERT DATA
-- ============================================

-- USERS
INSERT INTO Users VALUES 
(1, 'manager1', 'password', 'Trần Quốc Đạt', 'Manager', 0),
(2, 'employee1', 'password', 'Nguyễn Thị Hương', 'Employee', 0),
(3, 'customer1', 'password', 'Phạm Văn Nam', 'Customer', 100),
(4, 'customer2', 'password', 'Lê Thị Hồng', 'Customer', 50),
(5, 'customer3', 'password', 'Hoàng Anh Tuấn', 'Customer', 75),
(6, 'employee2', 'password', 'Bùi Thị Vân', 'Employee', 0),
(7, 'customer4', 'password', 'Dương Văn Kiên', 'Customer', 120),
(8, 'manager2', 'password', 'Vũ Thị Mỹ', 'Manager', 0),
(9, 'customer5', 'password', 'Tạ Văn Hiệp', 'Customer', 80),
(10, 'employee3', 'password', 'Đặng Thu Huyền', 'Employee', 0),
(11, 'customer6', 'password', 'Nơ Văn Sơn', 'Customer', 200),
(12, 'customer7', 'password', 'Phan Thị Kim', 'Customer', 60),
(13, 'customer8', 'password', 'Tô Văn Sơn', 'Customer', 90),
(14, 'customer9', 'password', 'Doan Thị Hồng Nhung', 'Customer', 150),
(15, 'customer10', 'password', 'Hồ Văn Linh', 'Customer', 110),
(16, 'customer11', 'password', 'Nguyễn Thị Tươi', 'Customer', 95),
(17, 'customer12', 'password', 'Võ Văn Khôi', 'Customer', 130);

-- CATEGORIES
INSERT INTO Categories VALUES 
(1, 'Khai Vị', 'Các món ăn khai vị'),
(2, 'Món Chính', 'Các món ăn chính'),
(3, 'Mì & Cơm', 'Mì và cơm'),
(4, 'Súp', 'Các loại súp'),
(5, 'Đồ Uống', 'Thức uống'),
(6, 'Tráng Miệng', 'Các món tráng miệng'),
(7, 'Salad', 'Các loại salad'),
(8, 'Thực Phẩm Nhanh', 'Thực phẩm nhanh chóng');

-- MENU ITEMS
INSERT INTO MenuItems VALUES 
(1, 'Gỏi Cuốn Tôm Thịt', 45000.00, 'https://example.com/images/goi-cuon.jpg', 1, 1),
(2, 'Nem Rán Hà Nội', 55000.00, 'https://example.com/images/nem-ran.jpg', 1, 1),
(3, 'Salad Trộn', 65000.00, 'https://example.com/images/salad-tron.jpg', 1, 7),
(4, 'Súp Bí Đỏ', 38000.00, 'https://example.com/images/sup-bi-do.jpg', 1, 4),
(5, 'Chả Giò Rán Bế', 48000.00, 'https://example.com/images/cha-gio.jpg', 1, 1),
(6, 'Gà Nướng Muối', 85000.00, 'https://example.com/images/ga-nuong.jpg', 1, 2),
(7, 'Cá Hấp Chanh', 95000.00, 'https://example.com/images/ca-hap.jpg', 1, 2),
(8, 'Tôm Húm Nướng', 125000.00, 'https://example.com/images/tom-hum.jpg', 1, 2),
(9, 'Phở Bò Hà Nội', 55000.00, 'https://example.com/images/pho-bo.jpg', 1, 4),
(10, 'Phở Gà', 50000.00, 'https://example.com/images/pho-ga.jpg', 1, 4),
(11, 'Bún Chả Hà Nội', 48000.00, 'https://example.com/images/bun-cha.jpg', 1, 3),
(12, 'Mỳ Ý Sốt Cà Chua', 52000.00, 'https://example.com/images/mi-y.jpg', 1, 3),
(13, 'Cơm Tấm Sườn Nướng', 60000.00, 'https://example.com/images/com-tam.jpg', 1, 3),
(14, 'Cơm Gà Hải Nam', 55000.00, 'https://example.com/images/com-ga.jpg', 1, 3),
(15, 'Cơm Chiên Dương Châu', 65000.00, 'https://example.com/images/com-chien.jpg', 1, 3),
(16, 'Bánh Mì Thịt Nướng', 25000.00, 'https://example.com/images/banh-mi.jpg', 1, 8),
(17, 'Bánh Mì Pâté Gan', 28000.00, 'https://example.com/images/banh-mi-pate.jpg', 1, 8),
(18, 'Bánh Mì Trứng', 22000.00, 'https://example.com/images/banh-mi-trung.jpg', 1, 8),
(19, 'Hamburger Bò', 35000.00, 'https://example.com/images/hamburger.jpg', 1, 8),
(20, 'Cà Phê Đen', 15000.00, 'https://example.com/images/ca-phe-den.jpg', 1, 5),
(21, 'Cà Phê Sữa', 18000.00, 'https://example.com/images/ca-phe-sua.jpg', 1, 5),
(22, 'Trà Đen', 10000.00, 'https://example.com/images/tra-den.jpg', 1, 5),
(23, 'Nước Cam', 12000.00, 'https://example.com/images/nuoc-cam.jpg', 1, 5),
(24, 'Coca Cola', 8000.00, 'https://example.com/images/coca.jpg', 1, 5),
(25, 'Bia Hơi', 5000.00, 'https://example.com/images/bia-hoi.jpg', 1, 5),
(26, 'Rượu Nếp', 80000.00, 'https://example.com/images/ruou-nep.jpg', 1, 5),
(27, 'Sinh Tố Xoài', 25000.00, 'https://example.com/images/sinh-to-xoai.jpg', 1, 5),
(28, 'Sinh Tố Dâu Tây', 28000.00, 'https://example.com/images/sinh-to-dau-tay.jpg', 1, 5),
(29, 'Bánh Flan', 15000.00, 'https://example.com/images/banh-flan.jpg', 1, 6),
(30, 'Tiramisu', 35000.00, 'https://example.com/images/tiramisu.jpg', 1, 6),
(31, 'Choco Mousse', 32000.00, 'https://example.com/images/choco-mousse.jpg', 1, 6),
(32, 'Kem Vani', 18000.00, 'https://example.com/images/kem-vani.jpg', 1, 6),
(33, 'Kem Sô Cô La', 20000.00, 'https://example.com/images/kem-socola.jpg', 1, 6),
(34, 'Chè Ba Màu', 20000.00, 'https://example.com/images/che-ba-mau.jpg', 1, 6),
(35, 'Bánh Ngọt Vị Dâu', 22000.00, 'https://example.com/images/banh-ngo-vi-dau.jpg', 1, 6),
(36, 'Lẩu Thái Cay', 85000.00, 'https://example.com/images/lau-thai-cay.jpg', 1, 2),
(37, 'Lẩu Mực Lạnh', 95000.00, 'https://example.com/images/lau-muc.jpg', 1, 2),
(38, 'Bò Nướng Kiểu Hàn', 120000.00, 'https://example.com/images/bo-nuong-han.jpg', 1, 2),
(39, 'Tôm Hùm Hấp Bia', 150000.00, 'https://example.com/images/tom-hum-hap-bia.jpg', 1, 2),
(40, 'Gà Quay Sốt Tiêu', 75000.00, 'https://example.com/images/ga-quay-sot-tieu.jpg', 1, 2),
(41, 'Vịt Nướng Bắc Kinh', 95000.00, 'https://example.com/images/vit-nuong-bac-kinh.jpg', 1, 2),
(42, 'Cua Sốt Ớt', 110000.00, 'https://example.com/images/cua-sot-ot.jpg', 1, 2),
(43, 'Cá Hồi Nướng Chanh Dây', 105000.00, 'https://example.com/images/ca-hoi-nuong.jpg', 1, 2),
(44, 'Xúc Banh Chó', 30000.00, 'https://example.com/images/xuc-banh-cho.jpg', 1, 8),
(45, 'Khoai Tây Chiên', 25000.00, 'https://example.com/images/khoai-tay-chien.jpg', 1, 8),
(46, 'Gà Rán Vàng', 45000.00, 'https://example.com/images/ga-ran-vang.jpg', 1, 8),
(47, 'Súp Tôm Thái', 48000.00, 'https://example.com/images/sup-tom-thai.jpg', 1, 4),
(48, 'Súp Bò Nấu Chậm', 52000.00, 'https://example.com/images/sup-bo-nau-cham.jpg', 1, 4),
(49, 'Rau Cuốn Tươi Tôm', 35000.00, 'https://example.com/images/rau-cuon-tuoi-tom.jpg', 1, 1),
(50, 'Vịt Tiềm Duệ Dương', 85000.00, 'https://example.com/images/vit-tiem-duey-duong.jpg', 1, 2),
(51, 'Gâu Luộc Bia', 65000.00, 'https://example.com/images/gau-luoc-bia.jpg', 1, 1),
(52, 'Hàu Nướng Muối', 55000.00, 'https://example.com/images/hau-nuong-muoi.jpg', 1, 1),
(53, 'Trứng Cua Ốc Cuốn', 42000.00, 'https://example.com/images/trung-cua-oc-cuon.jpg', 1, 1);

-- TABLES
INSERT INTO Tables VALUES 
(1, '1', 2, 'Available'),
(2, '2', 4, 'Available'),
(3, '3', 4, 'Available'),
(4, '4', 6, 'Occupied'),
(5, '5', 6, 'Available'),
(6, '6', 4, 'Available'),
(7, '7', 2, 'Occupied'),
(8, '8', 8, 'Available'),
(9, '9', 8, 'Available'),
(10, '10', 4, 'Available'),
(11, '11', 4, 'Available'),
(12, '12', 6, 'Available'),
(13, '13', 2, 'Available');

-- PROMOTIONS
INSERT INTO Promotions VALUES 
(1, 'Giảm 10% Tất Cả', 10.00, '2025-01-01 00:00:00', '2025-12-31 23:59:59'),
(2, 'Giảm 20% Thứ Ba', 20.00, '2025-01-01 00:00:00', '2025-12-31 23:59:59'),
(3, 'Giảm 15% Hóa Đơn Trên 500K', 15.00, '2025-01-01 00:00:00', '2025-12-31 23:59:59');
