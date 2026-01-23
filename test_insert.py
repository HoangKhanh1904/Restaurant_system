import mysql.connector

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

# First check current data
cursor.execute('SELECT COUNT(*) FROM MenuItems WHERE menu_item_id=11')
count = cursor.fetchone()[0]
print(f"Item 11 count before delete: {count}")

# Delete item 11
cursor.execute('DELETE FROM MenuItems WHERE menu_item_id=11')

# Insert with correct data
cursor.execute("""
    INSERT INTO MenuItems (menu_item_id, name, price, image_url, is_available, category_id) 
    VALUES (%s, %s, %s, %s, %s, %s)
""", (11, 'Bún Chả Hà Nội', 48000.00, 'https://example.com/images/bun-cha.jpg', 1, 3))

print("Inserted")

# Verify
cursor.execute('SELECT name FROM MenuItems WHERE menu_item_id=11')
result = cursor.fetchone()
print("Read back:", result[0])
print("Repr:", repr(result[0]))

cursor.close()
conn.close()
