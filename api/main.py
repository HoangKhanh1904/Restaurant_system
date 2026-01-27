from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import mysql.connector
import os
from datetime import datetime

app = Flask(__name__)

# --- CẤU HÌNH CƠ BẢN ---
app.config['JSON_AS_ASCII'] = False
app.json.ensure_ascii = False
CORS(app)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_db_connection():
    """Hàm kết nối Database"""
    return mysql.connector.connect(
        host='db',
        user='root',
        password='root',
        database='restaurant_db',
        port=3306,
        charset='utf8mb4'
    )

# =======================================================
# PHẦN 1: API CHO KHÁCH HÀNG (MENU & ORDER) - Đã Test OK
# =======================================================

@app.route('/api/menu/items', methods=['GET'])
def get_menu_items():
    try:
        category = request.args.get('category', default=0, type=int)
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        if category == 0:
            sql = "SELECT * FROM MenuItems WHERE is_available = 1"
            cursor.execute(sql)
        elif category == 2: # Gộp món chính
            sql = "SELECT * FROM MenuItems WHERE category_id IN (2, 5, 6, 7, 8) AND is_available = 1"
            cursor.execute(sql)
        else:
            sql = "SELECT * FROM MenuItems WHERE category_id = %s AND is_available = 1"
            cursor.execute(sql, (category,))

        items = cursor.fetchall()
        for item in items:
            if item['image_url'] and not item['image_url'].startswith('images/') and not item['image_url'].startswith('http'):
                item['image_url'] = f"images/{item['image_url']}"

        cursor.close()
        conn.close()
        return jsonify({'success': True, 'items': items}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/payment/checkout', methods=['POST'])
def checkout():
    conn = None
    try:
        data = request.json
        cart = data.get("cart", []) or data.get("items", [])
        if not cart: return jsonify({"success": False, "error": "Cart empty"}), 400

        user_id = data.get("user_id", 1)
        table_id = data.get("table_id")
        
        total = sum(float(i.get("price",0)) * int(i.get("quantity",1)) for i in cart)

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("INSERT INTO Orders (user_id, total_amount, status, created_at) VALUES (%s, %s, 'Pending', NOW())", (user_id, total))
        order_id = cursor.lastrowid

        for item in cart:
            p_id = item.get("id") or item.get("menu_item_id")
            cursor.execute("INSERT INTO OrderItems (order_id, menu_item_id, quantity, unit_price) VALUES (%s, %s, %s, %s)", 
                           (order_id, p_id, int(item.get("quantity",1)), float(item.get("price",0))))

        if table_id:
             cursor.execute("UPDATE Tables SET status = 'Occupied' WHERE table_id = %s", (table_id,))

        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"success": True, "order_id": order_id}), 201
    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

# =======================================================
# PHẦN 2: API ADMIN & BẾP (NEW - SCRUM 58, 59, 60)
# =======================================================

# [SCRUM-60] API Kitchen View: Lấy món đang chờ nấu
@app.route('/api/kitchen/orders', methods=['GET'])
def get_kitchen_orders():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        # Lấy các đơn Pending hoặc Preparing, kèm tên món ăn
        sql = """
            SELECT o.order_id, o.created_at, o.status, 
                   oi.quantity, m.name as dish_name 
            FROM Orders o
            JOIN OrderItems oi ON o.order_id = oi.order_id
            JOIN MenuItems m ON oi.menu_item_id = m.menu_item_id
            WHERE o.status IN ('Pending', 'Preparing')
            ORDER BY o.created_at ASC
        """
        cursor.execute(sql)
        orders = cursor.fetchall()
        conn.close()
        return jsonify({'success': True, 'orders': orders}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# [SCRUM-58] API Admin Product: Thêm món mới
@app.route('/api/admin/products', methods=['POST'])
def add_product():
    try:
        data = request.json
        conn = get_db_connection()
        cursor = conn.cursor()
        sql = """
            INSERT INTO MenuItems (name, description, price, category_id, image_url, is_available)
            VALUES (%s, %s, %s, %s, %s, 1)
        """
        vals = (data['name'], data.get('description',''), data['price'], data['category_id'], data['image_url'])
        cursor.execute(sql, vals)
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Added successfully'}), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# [SCRUM-58] API Admin Product: Xóa món
@app.route('/api/admin/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE MenuItems SET is_available = 0 WHERE menu_item_id = %s", (id,))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Deleted successfully'}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# [SCRUM-59] API Reports: Báo cáo doanh thu theo ngày
@app.route('/api/admin/reports/revenue', methods=['GET'])
def get_revenue_report():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT DATE(created_at) as date, SUM(total_amount) as total 
            FROM Orders 
            WHERE status != 'Cancelled'
            GROUP BY DATE(created_at)
            ORDER BY date DESC
            LIMIT 7
        """
        cursor.execute(sql)
        data = cursor.fetchall()
        
        # Chuyển đổi date object thành string để tránh lỗi JSON
        for row in data:
            row['date'] = row['date'].strftime('%Y-%m-%d')
            row['total'] = float(row['total'])

        conn.close()
        return jsonify({'success': True, 'report': data}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# --- STATIC FILES ---
@app.route('/')
def index(): return send_from_directory(BASE_DIR, 'index.html')
@app.route('/<path:filename>')
def serve_static(filename): return send_from_directory(BASE_DIR, filename)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)