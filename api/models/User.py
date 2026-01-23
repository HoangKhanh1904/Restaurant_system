from datetime import datetime
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from api.database import Database

# Lớp cha (Base Class) cho tất cả người dùng 
class User:
    def __init__(self, user_id, username, password, full_name, role):
        self.user_id = user_id
        self.username = username
        self.__password = password  # Encapsulation: Private attribute
        self.full_name = full_name
        self.role = role
        self.is_active = True

    def login(self, username, password):
        # [cite: 200] Logic đăng nhập
        return self.username == username and self.__password == password

    def logout(self):
        self.is_active = False

    @staticmethod
    def get_user_by_username(username):
        db = Database()
        query = "SELECT * FROM Users WHERE username = %s"
        result = db.fetch_one(query, (username,))
        if result:
            return User(result['user_id'], result['username'], result['password'], 
                       result['full_name'], result['role'])
        return None

    @staticmethod
    def get_user_by_id(user_id):
        db = Database()
        query = "SELECT * FROM Users WHERE user_id = %s"
        result = db.fetch_one(query, (user_id,))
        if result:
            return User(result['user_id'], result['username'], result['password'], 
                       result['full_name'], result['role'])
        return None

    def save_to_db(self):
        db = Database()
        query = """INSERT INTO Users (user_id, username, password, full_name, role, loyalty_points) 
                   VALUES (%s, %s, %s, %s, %s, %s)"""
        params = (self.user_id, self.username, self.__password, self.full_name, self.role, getattr(self, 'loyalty_points', 0))
        db.execute_query(query, params)

# Lớp Khách hàng kế thừa từ User 
class Customer(User):
    def __init__(self, user_id, username, password, full_name, phone="", loyalty_points=0):
        super().__init__(user_id, username, password, full_name, role="Customer")
        self.phone = phone
        self.loyalty_points = loyalty_points

    def view_menu(self):
        # [cite: 52] Khách hàng xem menu
        db = Database()
        items = db.fetch_all("SELECT * FROM MenuItems WHERE is_available = 1")
        return items

    def place_order(self, table_id, items_list):
        # [cite: 60] Khách hàng đặt món
        db = Database()
        query = """INSERT INTO Orders (order_date, status, user_id, table_id) 
                   VALUES (NOW(), 'New Order', %s, %s)"""
        order_id = db.execute_query(query, (self.user_id, table_id))
        
        if order_id:
            for item in items_list:
                item_query = """INSERT INTO OrderItems (quantity, unit_price, note, order_id, menu_item_id) 
                               VALUES (%s, %s, %s, %s, %s)"""
                db.execute_query(item_query, (item['qty'], item['price'], item.get('note', ''), order_id, item['menu_item_id']))
            return order_id
        return None

# Lớp Nhân viên kế thừa từ User 
class Employee(User):
    def __init__(self, user_id, username, password, full_name, employee_id, position):
        super().__init__(user_id, username, password, full_name, role="Employee")
        self.employee_id = employee_id
        self.position = position

    def take_order(self, table_id):
        # [cite: 173] Nhân viên phục vụ nhận đơn
        print(f"Nhân viên {self.full_name} nhận đơn cho bàn {table_id}")
        return True

    def update_order_status(self, order_id, status):
        db = Database()
        query = "UPDATE Orders SET status = %s WHERE order_id = %s"
        return db.execute_query(query, (status, order_id))

    def process_payment(self, order_id, amount, method):
        db = Database()
        query = """INSERT INTO Payments (amount, method, created_at, order_id) 
                   VALUES (%s, %s, NOW(), %s)"""
        return db.execute_query(query, (amount, method, order_id))

# Lớp Quản lý kế thừa từ Nhân viên 
class Manager(Employee):
    def __init__(self, user_id, username, password, full_name, employee_id):
        super().__init__(user_id, username, password, full_name, employee_id, position="Manager")

    def manage_menu(self, action, menu_item_id=None, **kwargs):
        # [cite: 126] Quản lý thực đơn (Thêm/Sửa/Xóa món)
        db = Database()
        if action == "add":
            query = """INSERT INTO MenuItems (name, price, image_url, is_available, category_id) 
                       VALUES (%s, %s, %s, %s, %s)"""
            params = (kwargs.get('name'), kwargs.get('price'), kwargs.get('image_url'), 
                     kwargs.get('is_available', True), kwargs.get('category_id'))
            return db.execute_query(query, params)
        elif action == "update":
            query = "UPDATE MenuItems SET name=%s, price=%s, is_available=%s WHERE menu_item_id=%s"
            params = (kwargs.get('name'), kwargs.get('price'), kwargs.get('is_available'), menu_item_id)
            return db.execute_query(query, params)
        elif action == "delete":
            query = "DELETE FROM MenuItems WHERE menu_item_id = %s"
            return db.execute_query(query, (menu_item_id,))

    def view_reports(self):
        # [cite: 143] Xem báo cáo doanh thu
        db = Database()
        
        revenue_query = "SELECT SUM(total_amount) as total_revenue FROM Orders"
        orders_query = "SELECT COUNT(*) as total_orders FROM Orders"
        avg_query = "SELECT AVG(total_amount) as avg_value FROM Orders"
        best_query = """SELECT mi.name, COUNT(oi.order_item_id) as count 
                        FROM OrderItems oi 
                        JOIN MenuItems mi ON oi.menu_item_id = mi.menu_item_id 
                        GROUP BY mi.name ORDER BY count DESC LIMIT 5"""
        
        revenue = db.fetch_one(revenue_query)
        orders = db.fetch_one(orders_query)
        avg = db.fetch_one(avg_query)
        best_dishes = db.fetch_all(best_query)
        
        return {
            'total_revenue': revenue,
            'total_orders': orders,
            'avg_value': avg,
            'best_dishes': best_dishes
        }

    def add_staff(self, user_id, username, password, full_name, employee_id, position):
        db = Database()
        user_query = """INSERT INTO Users (user_id, username, password, full_name, role) 
                        VALUES (%s, %s, %s, %s, 'Employee')"""
        db.execute_query(user_query, (user_id, username, password, full_name))
        return True

    def manage_promotion(self, action, promotion_id=None, **kwargs):
        db = Database()
        if action == "add":
            query = """INSERT INTO Promotions (name, discount_value, start_date, end_date) 
                       VALUES (%s, %s, %s, %s)"""
            params = (kwargs.get('name'), kwargs.get('discount_value'), 
                     kwargs.get('start_date'), kwargs.get('end_date'))
            return db.execute_query(query, params)
        elif action == "update":
            query = "UPDATE Promotions SET name=%s, discount_value=%s WHERE promotion_id=%s"
            params = (kwargs.get('name'), kwargs.get('discount_value'), promotion_id)
            return db.execute_query(query, params)
        elif action == "delete":
            query = "DELETE FROM Promotions WHERE promotion_id = %s"
            return db.execute_query(query, (promotion_id,))