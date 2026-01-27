#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Restaurant Order Management System - Flask API Server
Fixed version: Moved Checkout Logic BEFORE app.run()
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime
import mysql.connector
from mysql.connector import Error

# Get the parent directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create Flask app
app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False
CORS(app)

# Configure Flask
app.json.ensure_ascii = False
app.config['JSON_AS_ASCII'] = False
app.config['JSON_SORT_KEYS'] = False

# ==================== API TEST ROUTE ====================
@app.route('/api/test', methods=['GET'])
def test_connection():
    return jsonify({
        'success': True,
        'message': 'API is running!',
        'timestamp': datetime.now().isoformat()
    }), 200

# ==================== API AUTH ROUTES ====================
@app.route('/api/auth/login', methods=['POST'])
def api_login():
    try:
        data = request.json
        if not data or 'username' not in data or 'password' not in data:
            return jsonify({'success': False, 'message': 'Missing username or password'}), 400
        
        return jsonify({
            'success': True,
            'message': 'Login endpoint ready',
            'data': {'username': data.get('username')}
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/auth/register', methods=['POST'])
def api_register():
    try:
        data = request.json
        return jsonify({
            'success': True,
            'message': 'Register endpoint ready'
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ==================== API MENU ROUTES ====================
@app.route('/api/menu/items', methods=['GET'])
def get_menu_items():
    try:
        # Lấy tham số category từ URL (VD: ?category=1)
        category = request.args.get('category', default=0, type=int)
        
        # Kết nối Database
        conn = mysql.connector.connect(
            host='db', user='root', password='root', database='restaurant_db', port=3306, charset='utf8mb4'
        )
        cursor = conn.cursor(dictionary=True)
        
        # Câu lệnh SQL (Khớp với bảng MenuItems mới có cột menu_item_id)
        if category == 0:
            # Lấy tất cả món đang mở bán (is_available = 1)
            sql = """
                SELECT menu_item_id, name, price, image_url, category_id, is_available 
                FROM MenuItems 
                WHERE is_available = 1 
                ORDER BY menu_item_id
            """
            cursor.execute(sql)
        else:
            # Lấy món theo danh mục
            sql = """
                SELECT menu_item_id, name, price, image_url, category_id, is_available 
                FROM MenuItems 
                WHERE category_id = %s AND is_available = 1 
                ORDER BY menu_item_id
            """
            cursor.execute(sql, (category,))
        
        items = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'items': items}), 200
        
    except Exception as e:
        print(f"Lỗi lấy menu: {e}")
        return jsonify({'success': False, 'error': str(e), 'items': []}), 500

# ==================== API TABLE ROUTES ====================
# Lưu ý: Cần đảm bảo file api/models/Restaurant.py tồn tại
try:
    from api.models.Restaurant import Table, Reservation, Database
except ImportError:
    print("⚠️ Warning: Could not import models. Tables/Reservations may fail.")

@app.route('/api/tables', methods=['GET'])
def api_get_tables():
    try:
        tables = Table.get_all_tables()
        return jsonify({'success': True, 'tables': tables, 'count': len(tables)}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/tables/available', methods=['GET'])
def api_get_available_tables():
    try:
        tables = Table.get_available_tables()
        return jsonify({'success': True, 'tables': tables, 'count': len(tables)}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/tables/<int:table_id>/status', methods=['PUT'])
def api_update_table_status(table_id):
    try:
        data = request.json
        new_status = data.get('status')
        if new_status not in ['Available', 'Occupied', 'Reserved']:
            return jsonify({'success': False, 'error': 'INVALID_STATUS'}), 400

        table = Table.get_table_by_id(table_id)
        if not table:
            return jsonify({'success': False, 'error': 'TABLE_NOT_FOUND'}), 404

        table_obj = Table(table['table_id'], table['table_number'], table['capacity'])
        table_obj.update_status(new_status)
        return jsonify({'success': True, 'table_id': table_id, 'status': new_status}), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ==================== API RESERVATION ROUTES ====================
# ==================== SCRUM-41: API UPDATE ORDER STATUS ====================
@app.route('/api/orders/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    """
    Update status of a specific order
    Payload: { "status": "Completed" }
    """
    try:
        data = request.json
        new_status = data.get('status')
        
        # Danh sách trạng thái hợp lệ (Khớp với Database)
        valid_statuses = ['Pending', 'Preparing', 'Served', 'Completed', 'Cancelled']
        
        if new_status not in valid_statuses:
            return jsonify({'success': False, 'error': f'INVALID_STATUS. Allowed: {valid_statuses}'}), 400

        # Kết nối DB
        conn = mysql.connector.connect(
            host='db', user='root', password='root', database='restaurant_db', port=3306,charset='utf8mb4'
        )
        cursor = conn.cursor()
        
        # Kiểm tra đơn hàng có tồn tại không
        cursor.execute("SELECT order_id FROM orders WHERE order_id = %s", (order_id,))
        if not cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'error': 'ORDER_NOT_FOUND'}), 404

        # Cập nhật
        cursor.execute("UPDATE orders SET status = %s WHERE order_id = %s", (new_status, order_id))
        conn.commit()
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True, 
            'message': f'Order {order_id} updated to {new_status}',
            'order_id': order_id, 
            'status': new_status
        }), 200
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
@app.route('/api/reservations', methods=['POST'])
def api_create_reservation():
    try:
        data = request.json or {}
        user_id = data.get("user_id")
        table_id = data.get("table_id")
        reservation_time = data.get("reservation_time")
        guest_count = data.get("guest_count")

        if not all([user_id, table_id, reservation_time, guest_count]):
            return jsonify({"success": False, "error": "MISSING_FIELDS"}), 400

        table = Table.get_table_by_id(int(table_id))
        if not table:
            return jsonify({"success": False, "error": "TABLE_NOT_FOUND"}), 404
        if table.get("status") != "Available":
            return jsonify({"success": False, "error": "TABLE_NOT_AVAILABLE"}), 409
        if int(guest_count) > int(table.get("capacity", 0)):
            return jsonify({"success": False, "error": "EXCEED_CAPACITY"}), 400

        reservation = Reservation(None, int(user_id), int(table_id), str(reservation_time), int(guest_count))
        reservation_id = reservation.save_to_db()

        table_obj = Table(table["table_id"], table["table_number"], table["capacity"])
        table_obj.update_status("Reserved")

        return jsonify({"success": True, "message": "Reservation created", "reservation_id": reservation_id, "status": "Pending"}), 201
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# ==================== LOGIC TÍNH TOÁN & API CHECKOUT (ĐÃ CHUYỂN LÊN ĐÂY) ====================

# ==================== LOGIC TÍNH TOÁN & API CHECKOUT (FULL) ====================

def calculate_final_total(subtotal, discount=0):
    """
    SCRUM-47: Calculate final payment amount
    Formula: Subtotal + VAT (8%) + Service Charge (5%) - Discount
    """
    vat = subtotal * 0.08
    service_charge = subtotal * 0.05
    final_total = subtotal + vat + service_charge - discount

    return {
        "subtotal": round(subtotal, 2),
        "vat": round(vat, 2),
        "service_charge": round(service_charge, 2),
        "discount": round(discount, 2),
        "final_total": round(final_total, 2)
    }

@app.route('/api/payment/checkout', methods=['POST'])
def checkout():
    """
    SCRUM-40 & SCRUM-48: Handle Order Placement
    1. Calculate Total (Server-side)
    2. Save to Database (Orders & OrderItems table)
    """
    conn = None
    try:
        data = request.json
        cart = data.get("cart", []) # Định dạng: [{id: 1, quantity: 2, price: 50000}, ...]
        # Lưu ý: Cart.js gửi lên key là 'items', cần check lại frontend gửi 'cart' hay 'items'
        # Nếu Frontend gửi 'items', đổi dòng trên thành: cart = data.get("items", [])
        if not cart:
             cart = data.get("items", []) # Fallback nếu tên key khác
        
        user_id = data.get("user_id", 1) # Mặc định user 1 nếu thiếu
        table_id = data.get("table_id")
        discount = float(data.get("discount", 0))

        if not cart:
             return jsonify({"success": False, "error": "Giỏ hàng trống"}), 400

        # 1. TÍNH TOÁN LẠI TỔNG TIỀN (SCRUM-38/47)
        subtotal = 0
        for item in cart:
            # Nên query giá từ DB để bảo mật, ở đây tạm dùng giá gửi lên
            price = float(item.get("price", 0))
            qty = int(item.get("quantity", 1))
            subtotal += price * qty

        calc_result = calculate_final_total(subtotal, discount)
        final_total = calc_result['final_total']

        # 2. LƯU VÀO DATABASE (SCRUM-39)
        conn = mysql.connector.connect(
            host='localhost', user='root', password='root', database='restaurant_db', port=3307,charset='utf8mb4'
        )
        cursor = conn.cursor()
        
        # A. Insert bảng Orders
        cursor.execute("""
            INSERT INTO orders (user_id, total_amount, status, created_at)
            VALUES (%s, %s, 'Pending', NOW())
        """, (user_id, final_total))
        
        order_id = cursor.lastrowid # Lấy ID đơn vừa tạo

        # B. Insert bảng OrderItems
        for item in cart:
            # Cần đảm bảo frontend gửi đúng key 'id' hoặc 'product_id'
            p_id = item.get("id") or item.get("product_id") or item.get("menu_item_id")
            qty = int(item.get("quantity", 1))
            price = float(item.get("price", 0))
            
            cursor.execute("""
                INSERT INTO order_items (order_id, product_id, quantity, price)
                VALUES (%s, %s, %s, %s)
            """, (order_id, p_id, qty, price))
            
        # C. Nếu có bàn, cập nhật trạng thái bàn -> Occupied (Tùy chọn)
        if table_id:
             cursor.execute("UPDATE Tables SET status = 'Occupied' WHERE table_id = %s", (table_id,))

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({
            "success": True, 
            "message": "Đặt hàng thành công!",
            "order_id": order_id,
            "payment_info": calc_result
        }), 201

    except Exception as e:
        if conn: conn.rollback() # Hoàn tác nếu lỗi
        print("Lỗi Checkout:", e)
        return jsonify({"success": False, "error": str(e)}), 500

# ==================== STATIC FILE & HTML ROUTES ====================
@app.after_request
def set_charset(response):
    if response.content_type and 'json' in response.content_type:
        response.content_type = 'application/json; charset=utf-8'
    return response

@app.route('/')
def index():
    return send_from_directory(BASE_DIR, 'index.html')

@app.route('/<path:filename>.html') # Gom gọn các route .html
def serve_html(filename):
    return send_from_directory(BASE_DIR, f'{filename}.html')

@app.route('/<path:filepath>')
def serve_files(filepath):
    try:
        full_path = os.path.join(BASE_DIR, filepath)
        if not os.path.abspath(full_path).startswith(os.path.abspath(BASE_DIR)):
            return jsonify({'error': 'Access denied'}), 403
        if os.path.isfile(full_path):
            return send_from_directory(BASE_DIR, filepath)
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== MAIN EXECUTION ====================
# Đoạn này BẮT BUỘC phải nằm CUỐI CÙNG của file
if __name__ == "__main__":
    print("🚀 Khởi động Restaurant Order System API...")
    print(f"📍 BASE_DIR: {BASE_DIR}")
    print("📍 API chạy tại: http://localhost:5000")
    
    # In danh sách route để kiểm tra
    print("📋 Registered Routes:")
    for rule in app.url_map.iter_rules():
        if rule.endpoint != 'static':
            print(f"  - {rule.rule}")

    app.run(host='0.0.0.0', port=5000, debug=True, threaded=True)