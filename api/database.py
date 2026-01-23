import mysql.connector
from mysql.connector import Error
import os

class Database:
    def __init__(self):
        self.host = os.getenv('DB_HOST', 'localhost')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWORD', 'root')
        self.database = os.getenv('DB_NAME', 'restaurant_db')
        self.port = int(os.getenv('DB_PORT', 3306))
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port,
                autocommit=True,
                charset='utf8mb4',
                collation='utf8mb4_unicode_ci',
                use_unicode=True
            )
            if self.connection.is_connected():
                # Set connection charset
                cursor = self.connection.cursor()
                cursor.execute("SET NAMES utf8mb4")
                cursor.execute("SET CHARACTER SET utf8mb4")
                cursor.execute("SET character_set_connection=utf8mb4")
                cursor.close()
                return self.connection
        except Error as e:
            print(f"Lỗi kết nối MySQL: {e}")
            return None

    def execute_query(self, query, params=None):
        """Dùng cho INSERT, UPDATE, DELETE"""
        conn = self.connect()
        if conn:
            cursor = conn.cursor(dictionary=True)
            try:
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                conn.commit()
                return cursor.lastrowid
            except Error as e:
                print(f"Lỗi thực thi query: {e}")
                return None
            finally:
                cursor.close()
                conn.close()
        return None

    def fetch_all(self, query, params=None):
        """Dùng cho SELECT nhiều dòng"""
        conn = self.connect()
        if conn:
            cursor = conn.cursor(dictionary=True)
            try:
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                return cursor.fetchall()
            except Error as e:
                print(f"Lỗi thực thi query: {e}")
                return []
            finally:
                cursor.close()
                conn.close()
        return []

    def fetch_one(self, query, params=None):
        """Dùng cho SELECT một dòng"""
        conn = self.connect()
        if conn:
            cursor = conn.cursor(dictionary=True)
            try:
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                return cursor.fetchone()
            except Error as e:
                print(f"Lỗi thực thi query: {e}")
                return None
            finally:
                cursor.close()
                conn.close()
        return None