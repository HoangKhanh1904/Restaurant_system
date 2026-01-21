SET FOREIGN_KEY_CHECKS = 0;

-- ============================================
-- DROP TABLES (Không cần quan tâm thứ tự)
-- ============================================
DROP TABLE IF EXISTS CartItems;
DROP TABLE IF EXISTS Carts;
DROP TABLE IF EXISTS Ratings;
DROP TABLE IF EXISTS Reservations;
DROP TABLE IF EXISTS Payments;
DROP TABLE IF EXISTS OrderItems;
DROP TABLE IF EXISTS Orders;
DROP TABLE IF EXISTS Promotions;
DROP TABLE IF EXISTS Tables;
DROP TABLE IF EXISTS MenuItems;
DROP TABLE IF EXISTS Categories;
DROP TABLE IF EXISTS Users;
DROP TABLE IF EXISTS Invoices;


-- ============================================
-- BẬT LẠI KIỂM TRA FOREIGN KEY
-- ============================================
SET FOREIGN_KEY_CHECKS = 1;
-- ============================================
-- CREATE TABLES
-- ============================================

-- 1. Bảng User (Khóa chính: user_id)
CREATE TABLE Users (
  user_id INT PRIMARY KEY,
  username VARCHAR(50),
  password VARCHAR(255),
  full_name VARCHAR(100),
  role ENUM('Manager', 'Employee', 'Customer'),
  loyalty_points INT
);

-- 2. Bảng Categories
CREATE TABLE Categories (
  category_id INT PRIMARY KEY,
  name VARCHAR(100),
  description TEXT
);

-- 3. Bảng MenuItems (Khóa ngoại: category_id)
CREATE TABLE MenuItems (
  menu_item_id INT PRIMARY KEY,
  name VARCHAR(100),
  price DECIMAL(10,2),
  image_url VARCHAR(255),
  is_available BOOLEAN,
  category_id INT,
  FOREIGN KEY (category_id) REFERENCES Categories(category_id)
);

-- 4. Bảng Tables
CREATE TABLE Tables (
  table_id INT PRIMARY KEY,
  table_number VARCHAR(10),
  capacity INT,
  status VARCHAR(20)
);

-- 5. Bảng Promotions
CREATE TABLE Promotions (
  promotion_id INT PRIMARY KEY,
  name VARCHAR(100),
  discount_value DECIMAL(10,2),
  start_date DATETIME,
  end_date DATETIME
);

-- 6. Bảng Orders (Khóa ngoại: user, table, promotion)
CREATE TABLE Orders (
  order_id INT PRIMARY KEY,
  order_date DATETIME,
  total_amount DECIMAL(10,2),
  status VARCHAR(50),
  user_id INT,
  table_id INT,
  promotion_id INT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES Users(user_id),
  FOREIGN KEY (table_id) REFERENCES Tables(table_id),
  FOREIGN KEY (promotion_id) REFERENCES Promotions(promotion_id)
);


-- 7. Bảng OrderItems (Bảng trung gian N-N)
CREATE TABLE OrderItems (
  order_item_id INT PRIMARY KEY,
  quantity INT,
  unit_price DECIMAL(10,2),
  note VARCHAR(255),
  order_id INT,
  menu_item_id INT,
  FOREIGN KEY (order_id) REFERENCES Orders(order_id),
  FOREIGN KEY (menu_item_id) REFERENCES MenuItems(menu_item_id)
);

-- 8. Bảng Payments (Quan hệ 1-1 với Order -> Có UNIQUE)
CREATE TABLE Payments (
  payment_id INT PRIMARY KEY,
  amount DECIMAL(10,2),
  method VARCHAR(50),
  created_at DATETIME,
  order_id INT UNIQUE, 
  FOREIGN KEY (order_id) REFERENCES Orders(order_id)
);

-- 9. Bảng Reservations
CREATE TABLE Reservations (
  reservation_id INT PRIMARY KEY,
  reservation_time DATETIME,
  guest_count INT,
  user_id INT,
  table_id INT,
  FOREIGN KEY (user_id) REFERENCES Users(user_id),
  FOREIGN KEY (table_id) REFERENCES Tables(table_id)
);

-- 10. Bảng Ratings (Quan hệ 1-1 với Order -> Có UNIQUE)
CREATE TABLE Ratings (
  rating_id INT PRIMARY KEY,
  food_rating INT,
  service_rating INT,
  comment TEXT,
  order_id INT UNIQUE,
  FOREIGN KEY (order_id) REFERENCES Orders(order_id)
);

-- 11. Bảng Carts (Giỏ hàng - Mới bổ sung)
CREATE TABLE Carts (
  cart_id INT PRIMARY KEY,
  created_date DATETIME,
  user_id INT UNIQUE,
  FOREIGN KEY (user_id) REFERENCES Users(user_id)
);

-- 12. Bảng CartItems (Chi tiết giỏ hàng - Mới bổ sung)
CREATE TABLE CartItems (
  cart_item_id INT PRIMARY KEY,
  quantity INT,
  cart_id INT,
  menu_item_id INT,
  FOREIGN KEY (cart_id) REFERENCES Carts(cart_id),
  FOREIGN KEY (menu_item_id) REFERENCES MenuItems(menu_item_id)
);

-- 13. Bảng Invoices (Hóa đơn điện tử)
CREATE TABLE Invoices (
  invoice_id INT PRIMARY KEY,
  invoice_number VARCHAR(50),
  issue_date DATETIME,
  total_amount DECIMAL(10,2),
  order_id INT UNIQUE,
  FOREIGN KEY (order_id) REFERENCES Orders(order_id)
);

-- ============================================
-- INSERT DỮ LIỆU MẪU CHO TẤT CẢ CÁC BẢNG
-- ============================================

-- ============================================
-- 1. BẢNG USERS
-- ============================================
INSERT INTO Users (user_id, username, password, full_name, role, loyalty_points) VALUES
-- Managers
(1, 'admin', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Nguyễn Văn An', 'Manager', 0),
(2, 'manager01', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Trần Thị Bình', 'Manager', 0),

-- Employees
(3, 'emp001', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Lê Văn Cường', 'Employee', 0),
(4, 'emp002', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Phạm Thị Dung', 'Employee', 0),
(5, 'emp003', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Hoàng Văn Em', 'Employee', 0),
(6, 'emp004', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Vũ Thị Phượng', 'Employee', 0),
(7, 'emp005', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Đỗ Văn Giang', 'Employee', 0),

-- Customers
(8, 'customer01', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Nguyễn Minh Hà', 'Customer', 150),
(9, 'customer02', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Trần Văn Hùng', 'Customer', 320),
(10, 'customer03', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Lê Thị Lan', 'Customer', 0),
(11, 'customer04', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Phạm Quốc Khánh', 'Customer', 580),
(12, 'customer05', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Hoàng Thị Mai', 'Customer', 200),
(13, 'customer06', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Vũ Đức Nam', 'Customer', 0),
(14, 'customer07', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Đỗ Thị Oanh', 'Customer', 450),
(15, 'customer08', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Bùi Văn Phong', 'Customer', 120),
(16, 'customer09', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Ngô Thị Quỳnh', 'Customer', 0),
(17, 'customer10', '$2y$10$abcdefghijklmnopqrstuvwxyz123456', 'Lý Văn Sơn', 'Customer', 750);

-- ============================================
-- 2. BẢNG CATEGORIES
-- ============================================
INSERT INTO Categories (category_id, name, description) VALUES
(1, 'Món Khai Vị', 'Các món ăn khai vị nhẹ nhàng để bắt đầu bữa ăn'),
(2, 'Món Chính', 'Các món ăn chính phong phú và đa dạng'),
(3, 'Tráng Miệng', 'Các món tráng miệng ngọt ngào'),
(4, 'Đồ Uống', 'Nước giải khát, trà, cà phê và đồ uống có cồn'),
(5, 'Món Việt', 'Các món ăn truyền thống Việt Nam'),
(6, 'Món Âu', 'Các món ăn phương Tây'),
(7, 'Món Á', 'Các món ăn châu Á đa dạng'),
(8, 'Món Chay', 'Các món ăn chay healthy');

-- ============================================
-- 3. BẢNG MENUITEMS
-- ============================================

-- MÓN KHAI VỊ
INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) VALUES
(1, 'Gỏi Cuốn Tôm Thịt', 45000, 'https://example.com/images/goi-cuon.jpg', TRUE, 1),
(2, 'Nem Rán Hà Nội', 55000, 'https://example.com/images/nem-ran.jpg', TRUE, 1),
(3, 'Salad Trộn', 65000, 'https://example.com/images/salad-tron.jpg', TRUE, 1),
(4, 'Súp Bí Đỏ', 38000, 'https://example.com/images/sup-bi-do.jpg', TRUE, 1),
(5, 'Chả Giò Rế', 48000, 'https://example.com/images/cha-gio.jpg', TRUE, 1),
(6, 'Bánh Cuốn Thanh Trì', 42000, 'https://example.com/images/banh-cuon.jpg', TRUE, 1);

-- MÓN CHÍNH - MÓN VIỆT
INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) VALUES
(7, 'Phở Bò Tái', 75000, 'https://example.com/images/pho-bo.jpg', TRUE, 5),
(8, 'Bún Chả Hà Nội', 70000, 'https://example.com/images/bun-cha.jpg', TRUE, 5),
(9, 'Cơm Tấm Sườn Bì Chả', 68000, 'https://example.com/images/com-tam.jpg', TRUE, 5),
(10, 'Bún Bò Huế', 72000, 'https://example.com/images/bun-bo-hue.jpg', TRUE, 5),
(11, 'Bánh Xèo Miền Trung', 65000, 'https://example.com/images/banh-xeo.jpg', TRUE, 5),
(12, 'Cá Kho Tộ', 95000, 'https://example.com/images/ca-kho-to.jpg', TRUE, 5),
(13, 'Thịt Kho Tàu', 78000, 'https://example.com/images/thit-kho-tau.jpg', TRUE, 5),
(14, 'Gà Nướng Mật Ong', 125000, 'https://example.com/images/ga-nuong.jpg', TRUE, 5);

-- MÓN CHÍNH - MÓN ÂU
INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) VALUES
(15, 'Beefsteak Úc', 250000, 'https://example.com/images/beefsteak.jpg', TRUE, 6),
(16, 'Spaghetti Carbonara', 115000, 'https://example.com/images/carbonara.jpg', TRUE, 6),
(17, 'Pizza Hải Sản', 185000, 'https://example.com/images/pizza-hai-san.jpg', TRUE, 6),
(18, 'Gà Rô Ti Khoai Tây', 135000, 'https://example.com/images/ga-ro-ti.jpg', TRUE, 6),
(19, 'Cá Hồi Nướng Bơ Tỏi', 295000, 'https://example.com/images/ca-hoi-nuong.jpg', TRUE, 6),
(20, 'Pasta Pesto', 125000, 'https://example.com/images/pasta-pesto.jpg', FALSE, 6),
(21, 'Sườn Nướng BBQ', 168000, 'https://example.com/images/suon-bbq.jpg', TRUE, 6);

-- MÓN CHÍNH - MÓN Á
INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) VALUES
(22, 'Lẩu Thái Hải Sản', 320000, 'https://example.com/images/lau-thai.jpg', TRUE, 7),
(23, 'Sushi Set 12 Miếng', 245000, 'https://example.com/images/sushi-set.jpg', TRUE, 7),
(24, 'Mì Ramen Nhật Bản', 98000, 'https://example.com/images/ramen.jpg', TRUE, 7),
(25, 'Dimsum Tổng Hợp', 128000, 'https://example.com/images/dimsum.jpg', TRUE, 7),
(26, 'Cơm Chiên Dương Châu', 75000, 'https://example.com/images/com-chien.jpg', TRUE, 7),
(27, 'Pad Thai', 85000, 'https://example.com/images/pad-thai.jpg', TRUE, 7);

-- MÓN CHAY
INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) VALUES
(28, 'Bún Riêu Chay', 55000, 'https://example.com/images/bun-rieu-chay.jpg', TRUE, 8),
(29, 'Cơm Chiên Chay', 58000, 'https://example.com/images/com-chien-chay.jpg', TRUE, 8),
(30, 'Phở Chay', 52000, 'https://example.com/images/pho-chay.jpg', TRUE, 8),
(31, 'Canh Chua Chay', 48000, 'https://example.com/images/canh-chua-chay.jpg', TRUE, 8),
(32, 'Gỏi Cuốn Chay', 38000, 'https://example.com/images/goi-cuon-chay.jpg', TRUE, 8),
(33, 'Đậu Hủ Sốt Cà Chua', 45000, 'https://example.com/images/dau-hu-ca-chua.jpg', TRUE, 8);

-- TRÁNG MIỆNG
INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) VALUES
(40, 'Chè Thái', 32000, 'https://example.com/images/che-thai.jpg', TRUE, 3),
(41, 'Bánh Flan Caramen', 28000, 'https://example.com/images/flan.jpg', TRUE, 3),
(42, 'Kem Tươi Hoa Quả', 45000, 'https://example.com/images/kem-tuoi.jpg', TRUE, 3),
(43, 'Sương Sa Hot Lửa', 38000, 'https://example.com/images/suong-sa.jpg', TRUE, 3),
(44, 'Chè Bưởi', 30000, 'https://example.com/images/che-buoi.jpg', TRUE, 3),
(45, 'Tiramisu', 55000, 'https://example.com/images/tiramisu.jpg', TRUE, 3),
(46, 'Panna Cotta', 48000, 'https://example.com/images/panna-cotta.jpg', FALSE, 3),
(47, 'Mousse Chocolate', 52000, 'https://example.com/images/mousse.jpg', TRUE, 3);

-- ĐỒ UỐNG
INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) VALUES
(50, 'Trà Đào Cam Sả', 42000, 'https://example.com/images/tra-dao.jpg', TRUE, 4),
(51, 'Cà Phê Sữa Đá', 35000, 'https://example.com/images/ca-phe-sua-da.jpg', TRUE, 4),
(52, 'Nước Chanh Dây', 38000, 'https://example.com/images/chanh-day.jpg', TRUE, 4),
(53, 'Sinh Tố Bơ', 45000, 'https://example.com/images/sinh-to-bo.jpg', TRUE, 4),
(54, 'Trà Sữa Trân Châu', 48000, 'https://example.com/images/tra-sua.jpg', TRUE, 4),
(55, 'Nước Ép Cam Tươi', 40000, 'https://example.com/images/nuoc-ep-cam.jpg', TRUE, 4),
(56, 'Mojito', 65000, 'https://example.com/images/mojito.jpg', TRUE, 4),
(57, 'Heineken (Lon)', 35000, 'https://example.com/images/heineken.jpg', TRUE, 4),
(58, 'Coca Cola', 18000, 'https://example.com/images/coca.jpg', TRUE, 4),
(59, 'Nước Suối Lavie', 12000, 'https://example.com/images/lavie.jpg', TRUE, 4),
(60, 'Cappuccino', 48000, 'https://example.com/images/cappuccino.jpg', TRUE, 4),
(61, 'Trà Xanh Matcha', 52000, 'https://example.com/images/matcha.jpg', TRUE, 4);

-- ============================================
-- 4. BẢNG TABLES
-- ============================================
INSERT INTO Tables (table_id, table_number, capacity, status) VALUES
(1, 'B01', 2, 'Available'),
(2, 'B02', 2, 'Available'),
(3, 'B03', 4, 'Occupied'),
(4, 'B04', 4, 'Available'),
(5, 'B05', 4, 'Occupied'),
(6, 'B06', 6, 'Reserved'),
(7, 'B07', 6, 'Available'),
(8, 'B08', 8, 'Occupied'),
(9, 'B09', 8, 'Available'),
(10, 'B10', 10, 'Available'),
(11, 'VIP01', 12, 'Occupied'),
(12, 'VIP02', 15, 'Available'),
(13, 'VIP03', 20, 'Available');

-- ============================================
-- 5. BẢNG PROMOTIONS
-- ============================================
INSERT INTO Promotions (promotion_id, name, discount_value, start_date, end_date) VALUES
(1, 'Giảm giá đầu năm', 50000, '2025-01-01 00:00:00', '2025-01-15 23:59:59'),
(2, 'Khách hàng thân thiết', 100000, '2025-01-01 00:00:00', '2025-12-31 23:59:59'),
(3, 'Giảm giá cuối tuần', 75000, '2025-01-04 00:00:00', '2025-01-31 23:59:59'),
(4, 'Happy Hour', 30000, '2025-01-01 00:00:00', '2025-01-31 23:59:59'),
(5, 'Khuyến mãi sinh nhật', 150000, '2025-01-10 00:00:00', '2025-01-20 23:59:59');

-- ============================================
-- 6. BẢNG ORDERS
-- ============================================
INSERT INTO Orders (order_id, order_date, total_amount, status, user_id, table_id, promotion_id) VALUES
(1, '2025-01-01 12:30:00', 385000, 'Completed', 8, 3, 1),
(2, '2025-01-01 13:15:00', 520000, 'Completed', 9, 5, NULL),
(3, '2025-01-01 19:00:00', 890000, 'Completed', 10, 8, 2),
(4, '2025-01-02 11:30:00', 245000, 'Completed', 8, 1, NULL),
(5, '2025-01-02 12:15:00', 675000, 'Completed', 11, 6, 3),
(6, '2025-01-02 19:45:00', 1250000, 'Completed', 12, 11, 2),
(7, '2025-01-03 13:00:00', 420000, 'Completed', 9, 4, 4),
(8, '2025-01-03 13:45:00', 580000, 'Completed', 13, 7, NULL),
(9, '2025-01-03 20:15:00', 965000, 'Completed', 10, 8, NULL),
(10, '2025-01-04 11:15:00', 340000, 'Completed', 14, 2, 1),
(11, '2025-01-05 11:30:00', 420000, 'Preparing', 15, 5, NULL),
(12, '2025-01-05 12:00:00', 780000, 'Preparing', 11, 11, NULL),
(13, '2025-01-05 12:30:00', 1150000, 'Served', 16, 6, 3),
(14, '2025-01-05 12:45:00', 251000, 'Pending', 8, 9, NULL),
(15, '2025-01-05 13:15:00', 520000, 'Pending', 16, 11, 4);

-- ============================================
-- 7. BẢNG ORDERITEMS
-- ============================================

-- Order 1: Bàn 3
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(1, 2, 75000, '', 1, 7),
(2, 1, 70000, 'Ít rau', 1, 8),
(3, 2, 42000, '', 1, 50),
(4, 1, 65000, '', 1, 3);

-- Order 2: Bàn 5
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(5, 1, 250000, 'Chín vừa', 2, 15),
(6, 1, 185000, '', 2, 17),
(7, 2, 42000, '', 2, 50);

-- Order 3: Bàn 8 (Order lớn)
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(8, 2, 320000, 'Cay vừa', 3, 22),
(9, 1, 125000, '', 3, 14),
(10, 3, 35000, '', 3, 51);

-- Order 4: Bàn 1
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(11, 1, 68000, '', 4, 9),
(12, 1, 72000, 'Ít cay', 4, 10),
(13, 2, 35000, '', 4, 51);

-- Continue with line 355 fix
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(14, 1, 38000, '', 4, 4);

-- Order 5: Bàn 6
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(15, 2, 245000, '', 5, 23),
(16, 1, 115000, '', 5, 16),
(17, 3, 48000, '', 5, 54),
(18, 2, 32000, '', 5, 40);

-- Order 6: Bàn VIP01 (Order lớn - gia đình)
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(19, 3, 250000, 'Chín vừa, tái 1 phần', 6, 15),
(20, 2, 185000, '', 6, 17),
(21, 2, 128000, '', 6, 25),
(22, 4, 45000, '', 6, 3),
(23, 6, 48000, '', 6, 54),
(24, 3, 55000, '', 6, 45);

-- Order 7: Bàn 4
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(25, 2, 98000, 'Thêm trứng', 7, 24),
(26, 2, 75000, '', 7, 26),
(27, 2, 42000, '', 7, 50),
(28, 1, 48000, '', 7, 5);

-- Order 8: Bàn 7
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(29, 2, 135000, '', 8, 18),
(30, 1, 168000, '', 8, 21),
(31, 3, 40000, '', 8, 55),
(32, 2, 55000, '', 8, 45);

-- Order 9: Bàn 8
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(33, 2, 295000, '', 9, 19),
(34, 1, 185000, '', 9, 17),
(35, 3, 65000, '', 9, 56),
(36, 2, 52000, '', 9, 47);

-- Order 10: Bàn 2
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(37, 1, 70000, '', 10, 8),
(38, 1, 65000, '', 10, 11),
(39, 2, 55000, '', 10, 2),
(40, 2, 35000, '', 10, 51),
(41, 1, 38000, '', 10, 43);

-- Order 11: Đang chuẩn bị
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(42, 2, 85000, '', 11, 27),
(43, 1, 95000, '', 11, 12),
(44, 2, 45000, '', 11, 1),
(45, 3, 48000, '', 11, 54);

-- Order 12: Đang chuẩn bị
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(46, 1, 320000, 'Cay ít', 12, 22),
(47, 2, 125000, '', 12, 14),
(48, 1, 115000, '', 12, 16),
(49, 4, 42000, '', 12, 50);

-- Order 13: Đã phục vụ
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(50, 3, 250000, 'Chín vừa', 13, 15),
(51, 2, 185000, '', 13, 17),
(52, 3, 45000, '', 13, 53),
(53, 2, 55000, '', 13, 45);

-- Order 14: Mới đặt
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(54, 1, 75000, '', 14, 7),
(55, 1, 72000, 'Không hành', 14, 10),
(56, 2, 35000, '', 14, 51),
(57, 2, 32000, '', 14, 40);

-- Order 15: Mới đặt
INSERT INTO OrderItems (order_item_id, quantity, unit_price, note, order_id, menu_item_id) VALUES
(58, 2, 245000, '', 15, 23),
(59, 1, 28000, '', 15, 41);

-- ============================================
-- 8. BẢNG PAYMENTS
-- ============================================
INSERT INTO Payments (payment_id, amount, method, created_at, order_id) VALUES
(1, 385000, 'Cash', '2025-01-01 13:00:00', 1),
(2, 520000, 'Card', '2025-01-01 14:00:00', 2),
(3, 890000, 'Card', '2025-01-01 19:30:00', 3),
(4, 245000, 'Cash', '2025-01-02 12:00:00', 4),
(5, 675000, 'E-wallet', '2025-01-02 12:45:00', 5),
(6, 1250000, 'Bank Transfer', '2025-01-02 20:15:00', 6),
(7, 420000, 'Cash', '2025-01-03 13:30:00', 7),
(8, 580000, 'Card', '2025-01-03 14:15:00', 8),
(9, 965000, 'Card', '2025-01-03 20:45:00', 9),
(10, 340000, 'E-wallet', '2025-01-04 11:45:00', 10);

-- ============================================
-- 9. BẢNG RESERVATIONS
-- ============================================
INSERT INTO Reservations (reservation_id, reservation_time, guest_count, user_id, table_id) VALUES
-- Đặt bàn trong quá khứ (đã đến)
(1, '2025-01-01 18:00:00', 4, 8, 3),
(2, '2025-01-02 19:00:00', 6, 10, 6),
(3, '2025-01-03 12:00:00', 8, 12, 8),

-- Đặt bàn hôm nay
(4, '2025-01-05 18:30:00', 6, 13, 6),
(5, '2025-01-05 19:00:00', 12, 17, 11),

-- Đặt bàn tương lai
(6, '2025-01-06 12:00:00', 4, 9, 5),
(7, '2025-01-06 18:00:00', 8, 11, 8),
(8, '2025-01-07 19:00:00', 12, 14, 11),
(9, '2025-01-08 12:30:00', 6, 15, 7),
(10, '2025-01-10 18:00:00', 15, 16, 13);

-- ============================================
-- 10. BẢNG RATINGS
-- ============================================
INSERT INTO Ratings (rating_id, food_rating, service_rating, comment, order_id) VALUES
(1, 5, 5, 'Món ăn rất ngon, nhân viên phục vụ nhiệt tình!', 1),
(2, 4, 5, 'Pizza hơi mặn nhưng nhìn chung ok', 2),
(3, 5, 4, 'Lẩu Thái tuyệt vời, hơi chờ lâu chút', 3),
(4, 4, 4, 'Bình thường, giá hợp lý', 4),
(5, 5, 5, 'Sushi tươi ngon, không gian đẹp', 5),
(6, 5, 5, 'Đồ ăn ngon, phục vụ chu đáo. Sẽ quay lại!', 6),
(7, 3, 4, 'Ramen hơi nhạt, phục vụ tốt', 7),
(8, 4, 5, 'Gà Rô Ti rất ngon, staff thân thiện', 8),
(9, 5, 5, 'Cá hồi tuyệt vời, không gian sang trọng', 9),
(10, 4, 4, 'Ổn, sẽ giới thiệu bạn bè', 10);

-- ============================================
-- 11. BẢNG CARTS (Giỏ hàng hiện tại)
-- ============================================
INSERT INTO Carts (cart_id, created_date, user_id) VALUES
(1, '2025-01-05 10:00:00', 8),
(2, '2025-01-05 10:30:00', 9),
(3, '2025-01-05 11:00:00', 11),
(4, '2025-01-05 11:30:00', 13),
(5, '2025-01-05 12:00:00', 15);

-- ============================================
-- 12. BẢNG CARTITEMS
-- ============================================

-- Cart của customer01 (user_id=8)
INSERT INTO CartItems (cart_item_id, quantity, cart_id, menu_item_id) VALUES
(1, 2, 1, 7),
(2, 1, 1, 50),
(3, 1, 1, 40);

-- Cart của customer02 (user_id=9)
INSERT INTO CartItems (cart_item_id, quantity, cart_id, menu_item_id) VALUES
(4, 1, 2, 15),
(5, 1, 2, 17),
(6, 2, 2, 56);

-- Cart của customer04 (user_id=11)
INSERT INTO CartItems (cart_item_id, quantity, cart_id, menu_item_id) VALUES
(7, 3, 3, 23),
(8, 2, 3, 54);

-- Cart của customer06 (user_id=13)
INSERT INTO CartItems (cart_item_id, quantity, cart_id, menu_item_id) VALUES
(9, 2, 4, 22),
(10, 4, 4, 50),
(11, 1, 4, 45);

-- Cart của customer08 (user_id=15)
INSERT INTO CartItems (cart_item_id, quantity, cart_id, menu_item_id) VALUES
(12, 1, 5, 8),
(13, 1, 5, 10),
(14, 2, 5, 51);

-- ============================================
-- 13. BẢNG INVOICES (Hóa đơn điện tử)
-- ============================================
INSERT INTO Invoices (invoice_id, invoice_number, issue_date, total_amount, order_id) VALUES
(1, 'INV-2025-0001', '2025-01-01 13:00:00', 385000, 1),
(2, 'INV-2025-0002', '2025-01-01 14:00:00', 520000, 2),
(3, 'INV-2025-0003', '2025-01-01 19:30:00', 890000, 3),
(4, 'INV-2025-0004', '2025-01-02 12:00:00', 245000, 4),
(5, 'INV-2025-0005', '2025-01-02 12:45:00', 675000, 5),
(6, 'INV-2025-0006', '2025-01-02 20:15:00', 1250000, 6),
(7, 'INV-2025-0007', '2025-01-03 13:30:00', 420000, 7),
(8, 'INV-2025-0008', '2025-01-03 14:15:00', 580000, 8),
(9, 'INV-2025-0009', '2025-01-03 20:45:00', 965000, 9),
(10, 'INV-2025-0010', '2025-01-04 11:45:00', 340000, 10);
