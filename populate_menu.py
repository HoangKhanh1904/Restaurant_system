import mysql.connector

# List of all 53 menu items with correct Vietnamese names
menu_items = [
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
    (50, 'Vịt Tiềm Dưỡng Dương', 85000.00, 'https://example.com/images/vit-tiem-duong-duong.jpg', 1, 2),
    (51, 'Gâu Luộc Bia', 65000.00, 'https://example.com/images/gau-luoc-bia.jpg', 1, 1),
    (52, 'Hàu Nướng Muối', 55000.00, 'https://example.com/images/hau-nuong-muoi.jpg', 1, 1),
    (53, 'Trứng Cua Ốc Cuốn', 42000.00, 'https://example.com/images/trung-cua-oc-cuon.jpg', 1, 1),
]

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',
    database='restaurant_db',
    port=3307,
    charset='utf8mb4',
    use_unicode=True,
    autocommit=True
)

cursor = conn.cursor()

# Disable foreign key checks
cursor.execute('SET FOREIGN_KEY_CHECKS = 0')

# Delete all items
cursor.execute('DELETE FROM MenuItems')
print("Deleted all items")

# Insert all items
for item in menu_items:
    cursor.execute("""
        INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) 
        VALUES (%s, %s, %s, %s, %s, %s)
    """, item)

print(f"Inserted {len(menu_items)} items")

# Verify
cursor.execute('SELECT COUNT(*) FROM MenuItems')
count = cursor.fetchone()[0]
print(f"Total items in database: {count}")

# Test a few items
cursor.execute('SELECT menu_item_id, name FROM MenuItems WHERE menu_item_id IN (11, 36, 50)')
for row in cursor.fetchall():
    print(f"Item {row[0]}: {row[1]}")

# Re-enable foreign key checks
cursor.execute('SET FOREIGN_KEY_CHECKS = 1')

cursor.close()
conn.close()
