SET NAMES utf8mb4;

-- Insert Categories
INSERT INTO Categories (category_id, name, description) VALUES 
(1, 'Khai Vị', 'Các món ăn khai vị'),
(2, 'Món Chính', 'Các món ăn chính'),
(3, 'Mì & Cơm', 'Mì và cơm'),
(4, 'Súp', 'Các loại súp'),
(5, 'Đồ Uống', 'Thức uống'),
(6, 'Tráng Miệng', 'Các món tráng miệng'),
(7, 'Salad', 'Các loại salad'),
(8, 'Thực Phẩm Nhanh', 'Thực phẩm nhanh chóng');

-- Insert Menu Items (First 15)
INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) VALUES 
(1, 'Gỏi Cuốn Tôm Thịt', 45000.00, 'https://example.com/images/goi-cuon.jpg', 1, 1),
(2, 'Nem Rán Hà Nội', 55000.00, 'https://example.com/images/nem-ran.jpg', 1, 1),
(3, 'Salad Trộn', 65000.00, 'https://example.com/images/salad-tron.jpg', 1, 7),
(4, 'Súp Bí Đỏ', 38000.00, 'https://example.com/images/sup-bi-do.jpg', 1, 4),
(5, 'Chả Giò Rán Bế', 48000.00, 'https://example.com/images/cha-gio.jpg', 1, 1),
(6, 'Gà Nướng Muối', 85000.00, 'https://example.com/images/ga-nuong.jpg', 1, 2),
(7, 'Cá Hấp Chanh', 95000.00, 'https://example.com/images/ca-hap.jpg', 1, 2),
(8, 'Tôm Hùm Nướng', 125000.00, 'https://example.com/images/tom-hum.jpg', 1, 2),
(9, 'Phở Bò Hà Nội', 55000.00, 'https://example.com/images/pho-bo.jpg', 1, 4),
(10, 'Phở Gà', 50000.00, 'https://example.com/images/pho-ga.jpg', 1, 4),
(11, 'Bún Chả Hà Nội', 48000.00, 'https://example.com/images/bun-cha.jpg', 1, 3),
(12, 'Mỳ Ý Sốt Cà Chua', 52000.00, 'https://example.com/images/mi-y.jpg', 1, 3),
(13, 'Cơm Tấm Sườn Nướng', 60000.00, 'https://example.com/images/com-tam.jpg', 1, 3),
(14, 'Cơm Gà Hải Nam', 55000.00, 'https://example.com/images/com-ga.jpg', 1, 3),
(15, 'Cơm Chiên Dương Châu', 65000.00, 'https://example.com/images/com-chien.jpg', 1, 3);
