#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Restaurant Order Management System - Flask API Server
Fixed version with proper route ordering
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime
import mysql.connector
from mysql.connector import Error

# Get the parent directory (Restaurant_system root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create Flask app
app = Flask(__name__)
CORS(app)

# Configure Flask
app.json.ensure_ascii = False
app.config['JSON_AS_ASCII'] = False
app.config['JSON_SORT_KEYS'] = False

# ==================== API TEST ROUTE (MUST BE FIRST) ====================

@app.route('/api/test', methods=['GET'])
def test_connection():
    """Test API connection"""
    return jsonify({
        'success': True,
        'message': 'API is running!',
        'timestamp': datetime.now().isoformat()
    }), 200

# ==================== API AUTH ROUTES ====================

@app.route('/api/auth/login', methods=['POST'])
def api_login():
    """User login endpoint"""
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
    """User registration endpoint"""
    try:
        data = request.json
        return jsonify({
            'success': True,
            'message': 'Register endpoint ready'
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/menu/items', methods=['GET'])
def get_menu_items():
    """Get all menu items from database"""
    try:
        # Get category filter from query params
        category = request.args.get('category', default=0, type=int)
        
        # Connect to database
        conn = mysql.connector.connect(
            host='db',
            user='root',
            password='root',
            database='restaurant_db',
            port=3306
        )
        cursor = conn.cursor(dictionary=True)
        
        # Query based on category
        if category == 0:
            cursor.execute("""
                SELECT menu_item_id, name, price, image_url, category_id, is_available
                FROM MenuItems
                WHERE is_available = 1
                ORDER BY menu_item_id
            """)
        else:
            cursor.execute("""
                SELECT menu_item_id, name, price, image_url, category_id, is_available
                FROM MenuItems
                WHERE category_id = %s AND is_available = 1
                ORDER BY menu_item_id
            """, (category,))
        
        items = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'Menu items retrieved successfully',
            'items': items,
            'count': len(items)
        }), 200
        
    except Error as err:
        return jsonify({
            'success': False,
            'error': f'Database error: {err}',
            'items': []
        }), 500
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'items': []
        }), 500


# ==================== API TABLE ROUTES ====================

from api.models.Restaurant import Table

@app.route('/api/tables', methods=['GET'])
def api_get_tables():
    tables = Table.get_all_tables()
    return jsonify({
        'success': True,
        'tables': tables,
        'count': len(tables)
    }), 200


@app.route('/api/tables/available', methods=['GET'])
def api_get_available_tables():
    tables = Table.get_available_tables()
    return jsonify({
        'success': True,
        'tables': tables,
        'count': len(tables)
    }), 200


@app.route('/api/tables/<int:table_id>/status', methods=['PUT'])
def api_update_table_status(table_id):
    data = request.json
    new_status = data.get('status')

    if new_status not in ['Available', 'Occupied', 'Reserved']:
        return jsonify({'success': False, 'error': 'INVALID_STATUS'}), 400

    table = Table.get_table_by_id(table_id)
    if not table:
        return jsonify({'success': False, 'error': 'TABLE_NOT_FOUND'}), 404

    table_obj = Table(
        table['table_id'],
        table['table_number'],
        table['capacity']
    )
    table_obj.update_status(new_status)

    return jsonify({
        'success': True,
        'table_id': table_id,
        'status': new_status
    }), 200

# ==================== API RESERVATION ROUTES ====================

from api.models.Restaurant import Table, Reservation, Database

@app.route('/api/reservations', methods=['POST'])
def api_create_reservation():
    """
    Create a table reservation
    Body JSON:
    {
      "user_id": 1,
      "table_id": 3,
      "reservation_time": "2026-01-26 19:00:00",
      "guest_count": 4
    }
    """
    try:
        data = request.json or {}

        user_id = data.get("user_id")
        table_id = data.get("table_id")
        reservation_time = data.get("reservation_time")
        guest_count = data.get("guest_count")

        if not all([user_id, table_id, reservation_time, guest_count]):
            return jsonify({
                "success": False,
                "error": "MISSING_FIELDS",
                "required": ["user_id", "table_id", "reservation_time", "guest_count"]
            }), 400

        # Check table exists
        table = Table.get_table_by_id(int(table_id))
        if not table:
            return jsonify({"success": False, "error": "TABLE_NOT_FOUND"}), 404

        # Check status available
        if table.get("status") != "Available":
            return jsonify({"success": False, "error": "TABLE_NOT_AVAILABLE"}), 409

        # Check capacity
        if int(guest_count) > int(table.get("capacity", 0)):
            return jsonify({"success": False, "error": "EXCEED_CAPACITY"}), 400

        # Create reservation (Pending by default)
        reservation = Reservation(
            reservation_id=None,
            user_id=int(user_id),
            table_id=int(table_id),
            reservation_time=str(reservation_time),
            guest_count=int(guest_count)
        )
        reservation_id = reservation.save_to_db()

        # Update table status -> Reserved
        table_obj = Table(table["table_id"], table["table_number"], table["capacity"])
        table_obj.update_status("Reserved")

        return jsonify({
            "success": True,
            "message": "Reservation created",
            "reservation_id": reservation_id,
            "status": "Pending"
        }), 201

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


# ==================== UTF-8 CHARSET HEADER ====================

@app.after_request
def set_charset(response):
    """Set UTF-8 charset for JSON responses"""
    if response.content_type and 'json' in response.content_type:
        response.content_type = 'application/json; charset=utf-8'
    return response

# ==================== HTML PAGE ROUTES (SPECIFIC FIRST) ====================

@app.route('/')
def index():
    """Serve home page (index.html)"""
    print(f"[DEBUG] index() route handler CALLED!!!")
    try:
        result = send_from_directory(BASE_DIR, 'index.html')
        print(f"[DEBUG] Sending index.html - Success")
        return result
    except FileNotFoundError:
        print(f"[DEBUG] index.html NOT FOUND at {BASE_DIR}/index.html")
        return jsonify({'error': 'index.html not found'}), 404
    except Exception as e:
        print(f"[DEBUG] Exception in index(): {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/login.html')
def login_page():
    """Serve login page"""
    try:
        return send_from_directory(BASE_DIR, 'login.html')
    except:
        return jsonify({'error': 'login.html not found'}), 404

@app.route('/register.html')
def register_page():
    """Serve register page"""
    try:
        return send_from_directory(BASE_DIR, 'register.html')
    except:
        return jsonify({'error': 'register.html not found'}), 404

@app.route('/dashboard.html')
def dashboard_page():
    """Serve dashboard page"""
    try:
        return send_from_directory(BASE_DIR, 'dashboard.html')
    except:
        return jsonify({'error': 'dashboard.html not found'}), 404

@app.route('/settings.html')
def settings_page():
    """Serve settings page"""
    try:
        return send_from_directory(BASE_DIR, 'settings.html')
    except:
        return jsonify({'error': 'settings.html not found'}), 404

@app.route('/forgot-password.html')
def forgot_password_page():
    """Serve forgot password page"""
    try:
        return send_from_directory(BASE_DIR, 'forgot-password.html')
    except:
        return jsonify({'error': 'forgot-password.html not found'}), 404

# ==================== CATCH-ALL FOR STATIC FILES (MUST BE LAST) ====================

@app.route('/<path:filepath>')
def serve_files(filepath):
    """Serve all other static files (CSS, JS, images) - MUST BE LAST"""
    print(f"[DEBUG] serve_files() called with filepath: '{filepath}'")
    try:
        full_path = os.path.join(BASE_DIR, filepath)
        
        # Security check
        if not os.path.abspath(full_path).startswith(os.path.abspath(BASE_DIR)):
            return jsonify({'error': 'Access denied'}), 403
        
        # Serve the file
        if os.path.isfile(full_path):
            return send_from_directory(BASE_DIR, filepath)
        
        return jsonify({'error': f'File not found: {filepath}'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'success': False,
        'error': 'Not Found',
        'message': f'The requested path does not exist: {request.path}'
    }), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({
        'success': False,
        'error': 'Internal Server Error',
        'message': str(error)
    }), 500

# ==================== MAIN ====================

if __name__ == "__main__":
    print("🚀 Khởi động Restaurant Order System API...")
    print("📍 BASE_DIR:", BASE_DIR)
    print("📍 API chạy tại: http://localhost:5000")
    print("📍 Trang chủ: http://localhost:5000/")
    print("")
    
    # Show all registered routes IN ORDER
    print("📋 Registered Routes (in order):")
    for rule in app.url_map.iter_rules():
        if rule.endpoint != 'static':
            print(f"  - {rule.rule:40} -> {rule.endpoint}")
    print("")
    
    # Use Flask development server
    print("✅ Sử dụng Flask development server")
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
# ===================== Calculate_Final_Total ====================
def calculate_final_total(subtotal, discount=0):
    """
    SCRUM 47: Calculate final payment amount
    Formula: Subtotal + VAT (8%) + Service Charge (5%) - Discount
    """
    subtotal = float(subtotal)
    discount = float(discount)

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

@app.route("/checkout", methods=["POST"])
def checkout():
    data = request.json

    subtotal = float(data.get("subtotal", 0))
    discount = float(data.get("discount", 0))

    return jsonify(calculate_final_total(subtotal, discount))
if __name__ == "__main__":
    app.run(debug=True)
if __name__ == "__main__":
    print("TEST SCRUM 47")
    result = calculate_final_total(100000, 10000)
    print(result)
