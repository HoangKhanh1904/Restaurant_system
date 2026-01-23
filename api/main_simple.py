#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Restaurant Order Management System - Flask API Server - SIMPLIFIED
Minimal version to debug the issue
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
from datetime import datetime
import mysql.connector

# Get the parent directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

print(f"[INIT] BASE_DIR: {BASE_DIR}")
print(f"[INIT] Creating Flask app...")

# Create Flask app
app = Flask(__name__)
CORS(app)

print(f"[INIT] Flask app created")

# ==================== HOME PAGE ====================

@app.route('/')
def index():
    print("[HANDLER] index() called!")
    try:
        return send_from_directory(BASE_DIR, 'index.html')
    except Exception as e:
        print(f"[ERROR] {e}")
        return jsonify({'error': str(e)}), 404

@app.route('/login.html')
def login():
    try:
        return send_from_directory(BASE_DIR, 'login.html')
    except:
        return jsonify({'error': 'not found'}), 404

@app.route('/api/menu')
@app.route('/api/menu/items')
@app.route('/api/menu/items/category/<int:category_id>')
def get_menu(category_id=0):
    print(f"[HANDLER] get_menu() called with category_id={category_id}!")
    try:
        # Connect to MySQL
        conn = mysql.connector.connect(
            host='127.0.0.1',
            port=3307,
            user='root',
            password='root',
            database='restaurant_db',
            charset='utf8mb4'
        )
        cursor = conn.cursor(dictionary=True)
        
        # Query menu items (MenuItems table with menu_item_id as PK, image_url for image)
        if category_id > 0:
            sql = """
            SELECT m.menu_item_id, m.name, m.price, m.image_url, m.category_id,
                   c.name as category_name
            FROM MenuItems m
            LEFT JOIN Categories c ON m.category_id = c.category_id
            WHERE m.category_id = %s
            ORDER BY m.name
            """
            cursor.execute(sql, (category_id,))
        else:
            sql = """
            SELECT m.menu_item_id, m.name, m.price, m.image_url, m.category_id,
                   c.name as category_name
            FROM MenuItems m
            LEFT JOIN Categories c ON m.category_id = c.category_id
            ORDER BY m.name
            """
            cursor.execute(sql)
        
        items = cursor.fetchall()
        cursor.close()
        conn.close()
        
        # Return data
        data = []
        for item in items:
            data.append({
                'id': item['menu_item_id'],
                'name': item['name'],
                'price': float(item['price']) if item['price'] else 0,
                'image': item['image_url'] or '',
                'category': item['category_id'] or 0,
                'category_name': item['category_name'] or ''
            })
        
        print(f"[SUCCESS] Returned {len(data)} menu items")
        return jsonify({'data': data})
    
    except mysql.connector.Error as e:
        print(f"[ERROR] Database error: {e}")
        return jsonify({'error': str(e), 'data': []}), 500
    except Exception as e:
        print(f"[ERROR] {e}")
        return jsonify({'error': str(e), 'data': []}), 500

@app.route('/<path:filepath>')
def serve_files(filepath):
    print(f"[HANDLER] serve_files({filepath}) called!")
    try:
        full_path = os.path.join(BASE_DIR, filepath)
        if os.path.isfile(full_path):
            return send_from_directory(BASE_DIR, filepath)
        return jsonify({'error': 'not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

print(f"[INIT] Routes registered")

if __name__ == "__main__":
    print("🚀 Starting Flask server...")
    print(f"📍 BASE_DIR: {BASE_DIR}")
    print(f"📍 Running on http://127.0.0.1:5000")
    
    for rule in app.url_map.iter_rules():
        if rule.endpoint != 'static' and not rule.rule.startswith('/api'):
            print(f"  - {rule.rule:40} -> {rule.endpoint}")
    
    print("\n✅ Server đang chạy. Truy cập: http://127.0.0.1:5000\n")
    app.run(host='127.0.0.1', port=5000, debug=False, threaded=True)
