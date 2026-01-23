import mysql.connector

categories = [
    (1, 'Khai Vị', 'Các món ăn khai vị'),
    (2, 'Món Chính', 'Các món ăn chính'),
    (3, 'Mì & Cơm', 'Mì và cơm'),
    (4, 'Súp', 'Các loại súp'),
    (5, 'Đồ Uống', 'Thức uống'),
    (6, 'Tráng Miệng', 'Các món tráng miệng'),
    (7, 'Salad', 'Các loại salad'),
    (8, 'Thực Phẩm Nhanh', 'Thực phẩm nhanh chóng'),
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

# Disable FK for delete
cursor.execute('SET FOREIGN_KEY_CHECKS=0')

# Delete old categories
cursor.execute('DELETE FROM Categories')
print("Deleted old categories")

# Enable FK again
cursor.execute('SET FOREIGN_KEY_CHECKS=1')

# Insert categories
for cat in categories:
    cursor.execute("""
        INSERT INTO Categories (category_id, name, description) 
        VALUES (%s, %s, %s)
    """, cat)

print(f"Inserted {len(categories)} categories")

# Verify
cursor.execute('SELECT * FROM Categories')
for row in cursor.fetchall():
    print(f"Category {row[0]}: {row[1]}")

cursor.close()
conn.close()
