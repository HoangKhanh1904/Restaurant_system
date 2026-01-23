import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='root',
    database='restaurant_db',
    port=3307,
    charset='utf8mb4',
    use_unicode=True
)

cursor = conn.cursor(dictionary=True)
cursor.execute('SELECT menu_item_id, name FROM MenuItems WHERE menu_item_id = 11')
result = cursor.fetchone()
print("Name:", result['name'])
print("Repr:", repr(result['name']))

# Try fix
try:
    fixed = result['name'].encode('latin-1').decode('utf-8')
    print("Fixed:", fixed)
except Exception as e:
    print("Error:", e)

cursor.close()
conn.close()
