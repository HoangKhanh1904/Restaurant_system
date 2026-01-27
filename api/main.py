from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import mysql.connector
import os
from datetime import datetime

app = Flask(__name__)

# --- 1. CẤU HÌNH FIX LỖI FONT TIẾNG VIỆT & CORS ---
app.config['JSON_AS_ASCII'] = False
app.json.ensure_ascii = False
CORS(app)

# Thêm response headers để đảm bảo UTF-8
@app.after_request
def after_request(response):
    response.headers['Content-Type'] = 'application/json; charset=utf-8'
    return response

# Xác định thư mục gốc
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_db_connection():
    """Hàm kết nối Database chuẩn"""
    return mysql.connector.connect(
        host='db',           # Tên service trong Docker
        user='root',
        password='root',
        database='restaurant_db',
        port=3306,           # Cổng nội bộ
        charset='utf8mb4',   # Hỗ trợ tiếng Việt
        collation='utf8mb4_unicode_ci'
    )

# --- 2. API LẤY MENU (LOGIC GỘP NHÓM MỚI) ---
@app.route('/api/menu/items', methods=['GET'])
def get_menu_items():
    try:
        category = request.args.get('category', default=0, type=int)
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # LOGIC SQL:
        if category == 0:
            # Lấy tất cả
            sql = "SELECT menu_item_id, name, price, image_url, category_id, is_available FROM MenuItems WHERE is_available = 1"
            cursor.execute(sql)
            
        elif category == 2:
            # 👉 GỘP NHÓM: Nếu bấm "Món Chính" (2) -> Lấy cả Việt(5), Âu(6), Á(7), Chay(8)
            sql = """
                SELECT menu_item_id, name, price, image_url, category_id, is_available 
                FROM MenuItems 
                WHERE category_id IN (2, 5, 6, 7, 8) AND is_available = 1
            """
            cursor.execute(sql)
            
        else:
            # Các mục khác (Khai vị, Tráng miệng, Đồ uống...) lấy đúng ID
            sql = "SELECT menu_item_id, name, price, image_url, category_id, is_available FROM MenuItems WHERE category_id = %s AND is_available = 1"
            cursor.execute(sql, (category,))

        items = cursor.fetchall()
        
        # Xử lý đường dẫn ảnh (Thêm prefix images/ nếu thiếu)
        for item in items:
            if item['image_url'] and not item['image_url'].startswith('images/') and not item['image_url'].startswith('http'):
                item['image_url'] = f"images/{item['image_url']}"

        cursor.close()
        conn.close()
        return jsonify({'success': True, 'items': items}), 200
    except Exception as e:
        print(f"Lỗi lấy menu: {e}") # In lỗi ra log để debug
        return jsonify({'success': False, 'error': str(e), 'items': []}), 500

# --- 3. API ĐẶT HÀNG (CHECKOUT) ---
@app.route('/api/payment/checkout', methods=['POST'])
def checkout():
    conn = None
    try:
        data = request.json
        cart = data.get("cart", []) or data.get("items", [])
        
        if not cart:
            return jsonify({"success": False, "error": "Giỏ hàng trống"}), 400

        user_id = data.get("user_id", 1)
        table_id = data.get("table_id")
        
        # Tính tiền
        total_amount = 0
        for item in cart:
            price = float(item.get("price", 0))
            qty = int(item.get("quantity", 1))
            total_amount += price * qty

        conn = get_db_connection()
        cursor = conn.cursor()

        # Insert Orders
        cursor.execute("INSERT INTO Orders (user_id, total_amount, status, created_at) VALUES (%s, %s, 'Pending', NOW())", (user_id, total_amount))
        order_id = cursor.lastrowid

        # Insert OrderItems
        for item in cart:
            p_id = item.get("id") or item.get("menu_item_id")
            qty = int(item.get("quantity", 1))
            price = float(item.get("price", 0))
            cursor.execute("INSERT INTO OrderItems (order_id, menu_item_id, quantity, unit_price) VALUES (%s, %s, %s, %s)", (order_id, p_id, qty, price))

        if table_id:
             cursor.execute("UPDATE Tables SET status = 'Occupied' WHERE table_id = %s", (table_id,))

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({"success": True, "message": "Đặt hàng thành công", "order_id": order_id}), 201

    except Exception as e:
        if conn: conn.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

# --- 4. PHỤC VỤ FILE TĨNH ---
@app.route('/')
def index():
    return send_from_directory(BASE_DIR, 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory(BASE_DIR, filename)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)