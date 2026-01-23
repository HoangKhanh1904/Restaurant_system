#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Restaurant Order Management System - Flask API Server
Main Flask application with all endpoints and static file serving
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime

# Get the parent directory (Restaurant_system root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create Flask app
app = Flask(__name__)
CORS(app)

# Configure Flask
app.json.ensure_ascii = False
app.config['JSON_AS_ASCII'] = False
app.config['JSON_SORT_KEYS'] = False

# ==================== STATIC FILES & HOME PAGE ====================

@app.route('/')
def index():
    """Serve home page (index.html)"""
    print(f"[DEBUG] index() called, serving from: {BASE_DIR}")
    try:
        return send_from_directory(BASE_DIR, 'index.html')
    except FileNotFoundError:
        return jsonify({'error': 'index.html not found', 'path': BASE_DIR}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/login.html')
def login():
    """Serve login page"""
    try:
        return send_from_directory(BASE_DIR, 'login.html')
    except:
        return jsonify({'error': 'login.html not found'}), 404

@app.route('/register.html')
def register():
    """Serve register page"""
    try:
        return send_from_directory(BASE_DIR, 'register.html')
    except:
        return jsonify({'error': 'register.html not found'}), 404

@app.route('/dashboard.html')
def dashboard():
    """Serve dashboard page"""
    try:
        return send_from_directory(BASE_DIR, 'dashboard.html')
    except:
        return jsonify({'error': 'dashboard.html not found'}), 404

@app.route('/settings.html')
def settings():
    """Serve settings page"""
    try:
        return send_from_directory(BASE_DIR, 'settings.html')
    except:
        return jsonify({'error': 'settings.html not found'}), 404

@app.route('/forgot-password.html')
def forgot_password():
    """Serve forgot password page"""
    try:
        return send_from_directory(BASE_DIR, 'forgot-password.html')
    except:
        return jsonify({'error': 'forgot-password.html not found'}), 404

@app.route('/<path:filepath>')
def serve_files(filepath):
    """Serve all other static files (CSS, JS, images)"""
    # Prevent serving api requests through this route
    if filepath.startswith('api'):
        return jsonify({'error': 'Use /api routes for API calls'}), 400
    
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

# ==================== UTF-8 CHARSET HEADER ====================

@app.after_request
def set_charset(response):
    """Set UTF-8 charset for JSON responses"""
    if response.content_type and 'json' in response.content_type:
        response.content_type = 'application/json; charset=utf-8'
    return response

# ==================== API ROUTES ====================

@app.route('/api/test', methods=['GET'])
def test_connection():
    """Test API connection"""
    return jsonify({
        'success': True,
        'message': 'API is running!',
        'timestamp': datetime.now().isoformat()
    }), 200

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
    """Get all menu items"""
    return jsonify({
        'success': True,
        'message': 'Menu items endpoint ready',
        'items': []
    }), 200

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
    
    # Show all registered routes
    print("📋 Registered Routes:")
    for rule in app.url_map.iter_rules():
        print(f"  - {rule}")
    print("")
    
    # Use Flask development server
    print("✅ Sử dụng Flask development server")
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
