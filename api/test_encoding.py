#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import mysql.connector
import sys

def test_database_encoding():
    """Kiểm tra encoding của database và dữ liệu mẫu"""
    try:
        # Kết nối với charset utf8mb4
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='root',
            database='restaurant_db',
            port=3307,
            charset='utf8mb4',
            collation='utf8mb4_unicode_ci'
        )
        
        cursor = conn.cursor(dictionary=True)
        
        # Kiểm tra charset của database
        cursor.execute("SELECT DEFAULT_CHARACTER_SET_NAME, DEFAULT_COLLATION_NAME FROM information_schema.SCHEMATA WHERE SCHEMA_NAME = 'restaurant_db'")
        db_info = cursor.fetchone()
        print(f"Database charset: {db_info}")
        
        # Kiểm tra charset của table
        cursor.execute("SELECT TABLE_NAME, TABLE_COLLATION FROM information_schema.TABLES WHERE TABLE_SCHEMA = 'restaurant_db' AND TABLE_NAME = 'MenuItems'")
        table_info = cursor.fetchone()
        print(f"Table collation: {table_info}")
        
        # Lấy 5 món ăn đầu tiên để test
        cursor.execute("SELECT menu_item_id, name, price FROM MenuItems LIMIT 5")
        items = cursor.fetchall()
        
        print("\n=== DỮ LIỆU MẪU TỪ DATABASE ===")
        for item in items:
            name = item['name']
            print(f"ID: {item['menu_item_id']}, Name: {name}, Price: {item['price']}")
            
            # Kiểm tra xem có ký tự tiếng Việt bị lỗi không
            if any(char in name for char in ['Ã', '¸', '¡', 'ª', 'º', '¬', '­', '®', '¯']):
                print(f"  ⚠️  CÓ LỖI ENCODING: {repr(name)}")
            else:
                print(f"  ✅ Encoding OK")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"Lỗi: {e}")
        return False
    
    return True

if __name__ == "__main__":
    test_database_encoding()
