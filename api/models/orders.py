from datetime import datetime
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from api.database import Database

# [cite: 83] Thông tin đơn hàng
class Order:
    def __init__(self, order_id, table_id, customer_id=None):
        self.order_id = order_id
        self.table_id = table_id
        self.customer_id = customer_id
        self.items = []
        self.status = "New Order"
        self.created_at = datetime.now()
        self.total_amount = 0

    def add_item(self, menu_item_id, quantity, unit_price, note=""):
        # [cite: 71] Thêm món và ghi chú
        self.items.append({
            "menu_item_id": menu_item_id,
            "qty": quantity,
            "unit_price": unit_price,
            "note": note
        })

    def calculate_total(self):
        total = sum(item["unit_price"] * item["qty"] for item in self.items)
        self.total_amount = total
        return total

    def save_to_db(self):
        db = Database()
        query = """INSERT INTO Orders (order_date, total_amount, status, user_id, table_id, created_at) 
                   VALUES (NOW(), %s, %s, %s, %s, NOW())"""
        order_id = db.execute_query(query, (self.total_amount, self.status, self.customer_id, self.table_id))
        
        if order_id:
            for item in self.items:
                item_query = """INSERT INTO OrderItems (quantity, unit_price, note, order_id, menu_item_id) 
                               VALUES (%s, %s, %s, %s, %s)"""
                db.execute_query(item_query, (item['qty'], item['unit_price'], item['note'], order_id, item['menu_item_id']))
        return order_id

    @staticmethod
    def get_order_by_id(order_id):
        db = Database()
        query = "SELECT * FROM Orders WHERE order_id = %s"
        return db.fetch_one(query, (order_id,))

    @staticmethod
    def get_orders_by_table(table_id):
        db = Database()
        query = "SELECT * FROM Orders WHERE table_id = %s ORDER BY created_at DESC"
        return db.fetch_all(query, (table_id,))

    def update_status(self, new_status):
        db = Database()
        query = "UPDATE Orders SET status = %s WHERE order_id = %s"
        db.execute_query(query, (new_status, self.order_id))
        self.status = new_status

# [cite: 89] Xử lý thanh toán
class Payment:
    def __init__(self, payment_id, order_id, amount, method):
        self.payment_id = payment_id
        self.order_id = order_id
        self.amount = amount
        self.method = method  # Cash, Card, E-wallet [cite: 97]
        self.status = "Pending"
        self.created_at = datetime.now()

    def process_payment(self):
        # [cite: 104] Lưu thông tin giao dịch
        db = Database()
        query = """INSERT INTO Payments (amount, method, created_at, order_id) 
                   VALUES (%s, %s, NOW(), %s)"""
        payment_id = db.execute_query(query, (self.amount, self.method, self.order_id))
        
        if payment_id:
            # [cite: 105] Giải phóng bàn
            order_query = "UPDATE Orders SET status = 'Completed' WHERE order_id = %s"
            db.execute_query(order_query, (self.order_id,))
            
            table_query = "UPDATE Tables SET status = 'Available' WHERE table_id IN (SELECT table_id FROM Orders WHERE order_id = %s)"
            db.execute_query(table_query, (self.order_id,))
            
            self.status = "Completed"
            return payment_id
        return None

    @staticmethod
    def get_payment_by_order(order_id):
        db = Database()
        query = "SELECT * FROM Payments WHERE order_id = %s"
        return db.fetch_one(query, (order_id,))

# Lớp hóa đơn điện tử
class Invoice:
    def __init__(self, invoice_id, order_id, issue_date=None):
        self.invoice_id = invoice_id
        self.order_id = order_id
        self.issue_date = issue_date or datetime.now()
        self.items = []
        self.subtotal = 0
        self.service_charge = 0
        self.vat = 0
        self.total = 0

    def calculate_totals(self, service_charge_percent=5, vat_percent=10):
        order = Order.get_order_by_id(self.order_id)
        if order:
            self.subtotal = order['total_amount']
            self.service_charge = self.subtotal * (service_charge_percent / 100)
            self.vat = self.subtotal * (vat_percent / 100)
            self.total = self.subtotal + self.service_charge + self.vat
            return self.total
        return 0

    def save_to_db(self):
        db = Database()
        query = """INSERT INTO Invoices (invoice_number, issue_date, total_amount, order_id) 
                   VALUES (%s, NOW(), %s, %s)"""
        invoice_number = f"INV-{self.order_id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        return db.execute_query(query, (invoice_number, self.total, self.order_id))

# Lớp đánh giá và phản hồi
class Rating:
    def __init__(self, rating_id, order_id, food_rating, service_rating, comment=""):
        self.rating_id = rating_id
        self.order_id = order_id
        self.food_rating = food_rating  # 1-5 stars
        self.service_rating = service_rating  # 1-5 stars
        self.comment = comment
        self.created_at = datetime.now()

    def save_to_db(self):
        db = Database()
        query = """INSERT INTO Ratings (food_rating, service_rating, comment, order_id) 
                   VALUES (%s, %s, %s, %s)"""
        return db.execute_query(query, (self.food_rating, self.service_rating, self.comment, self.order_id))

    @staticmethod
    def get_rating_by_order(order_id):
        db = Database()
        query = "SELECT * FROM Ratings WHERE order_id = %s"
        return db.fetch_one(query, (order_id,))

    @staticmethod
    def get_average_ratings():
        db = Database()
        query = """SELECT AVG(food_rating) as avg_food, AVG(service_rating) as avg_service 
                   FROM Ratings"""
        return db.fetch_one(query)