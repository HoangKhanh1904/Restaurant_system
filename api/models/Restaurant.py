import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from api.database import Database
from datetime import datetime

# [cite: 62] Thông tin chi tiết món ăn
class MenuItem:
    def __init__(self, item_id, name, description, price, image_url, category):
        self.item_id = item_id
        self.name = name
        self.description = description
        self.price = price
        self.image_url = image_url
        self.category = category
        self.is_available = True
        self.rating = 0

    def update_price(self, new_price):
        self.price = new_price
        db = Database()
        query = "UPDATE MenuItems SET price = %s WHERE menu_item_id = %s"
        db.execute_query(query, (new_price, self.item_id))

    def update_availability(self, is_available):
        self.is_available = is_available
        db = Database()
        query = "UPDATE MenuItems SET is_available = %s WHERE menu_item_id = %s"
        db.execute_query(query, (is_available, self.item_id))

    @staticmethod
    def get_all_menu_items():
        db = Database()
        query = """SELECT m.*, c.name as category_name FROM MenuItems m 
                  LEFT JOIN Categories c ON m.category_id = c.category_id 
                  WHERE m.is_available = 1"""
        return db.fetch_all(query)

    @staticmethod
    def get_items_by_category(category_id):
        db = Database()
        query = """SELECT m.*, c.name as category_name FROM MenuItems m 
                  LEFT JOIN Categories c ON m.category_id = c.category_id 
                  WHERE m.category_id = %s AND m.is_available = 1"""
        return db.fetch_all(query, (category_id,))

    @staticmethod
    def search_by_name(keyword):
        db = Database()
        query = """SELECT m.*, c.name as category_name FROM MenuItems m 
                  LEFT JOIN Categories c ON m.category_id = c.category_id 
                  WHERE m.name LIKE %s AND m.is_available = 1"""
        return db.fetch_all(query, (f"%{keyword}%",))

# [cite: 110] Quản lý Bàn ăn
class Table:
    def __init__(self, table_id, table_number, capacity):
        self.table_id = table_id
        self.table_number = table_number
        self.capacity = capacity
        self.status = "Available"  # Available, Occupied, Reserved [cite: 111]

    def update_status(self, new_status):
        self.status = new_status
        db = Database()
        query = "UPDATE Tables SET status = %s WHERE table_id = %s"
        db.execute_query(query, (new_status, self.table_id))

    @staticmethod
    def get_all_tables():
        db = Database()
        query = "SELECT * FROM Tables"
        return db.fetch_all(query)

    @staticmethod
    def get_table_by_id(table_id):
        db = Database()
        query = "SELECT * FROM Tables WHERE table_id = %s"
        return db.fetch_one(query, (table_id,))

    @staticmethod
    def get_available_tables():
        db = Database()
        query = "SELECT * FROM Tables WHERE status = 'Available'"
        return db.fetch_all(query)

    @staticmethod
    def get_occupied_tables():
        db = Database()
        query = "SELECT * FROM Tables WHERE status = 'Occupied'"
        return db.fetch_all(query)

# Lớp giỏ hàng
class Cart:
    def __init__(self, cart_id, user_id):
        self.cart_id = cart_id
        self.user_id = user_id
        self.items = []
        self.created_date = datetime.now()

    def add_item(self, menu_item_id, quantity):
        db = Database()
        # Check if item already in cart
        query = "SELECT * FROM CartItems WHERE cart_id = %s AND menu_item_id = %s"
        existing = db.fetch_one(query, (self.cart_id, menu_item_id))
        
        if existing:
            # Update quantity
            update_query = "UPDATE CartItems SET quantity = quantity + %s WHERE cart_id = %s AND menu_item_id = %s"
            db.execute_query(update_query, (quantity, self.cart_id, menu_item_id))
        else:
            # Add new item
            insert_query = "INSERT INTO CartItems (quantity, cart_id, menu_item_id) VALUES (%s, %s, %s)"
            db.execute_query(insert_query, (quantity, self.cart_id, menu_item_id))
        
        self.items.append({"menu_item_id": menu_item_id, "quantity": quantity})

    def remove_item(self, menu_item_id):
        db = Database()
        query = "DELETE FROM CartItems WHERE cart_id = %s AND menu_item_id = %s"
        db.execute_query(query, (self.cart_id, menu_item_id))
        self.items = [item for item in self.items if item['menu_item_id'] != menu_item_id]

    def update_quantity(self, menu_item_id, quantity):
        db = Database()
        if quantity <= 0:
            self.remove_item(menu_item_id)
        else:
            query = "UPDATE CartItems SET quantity = %s WHERE cart_id = %s AND menu_item_id = %s"
            db.execute_query(query, (quantity, self.cart_id, menu_item_id))

    def get_cart_items(self):
        db = Database()
        query = """SELECT ci.cart_item_id, ci.menu_item_id, ci.quantity, mi.name, mi.price
                   FROM CartItems ci
                   JOIN MenuItems mi ON ci.menu_item_id = mi.menu_item_id
                   WHERE ci.cart_id = %s"""
        return db.fetch_all(query, (self.cart_id,))

    def clear_cart(self):
        db = Database()
        query = "DELETE FROM CartItems WHERE cart_id = %s"
        db.execute_query(query, (self.cart_id,))
        self.items = []

    def calculate_total(self):
        items = self.get_cart_items()
        total = sum(item['price'] * item['quantity'] for item in items)
        return total

    @staticmethod
    def get_cart_by_user(user_id):
        db = Database()
        query = "SELECT * FROM Carts WHERE user_id = %s"
        cart_data = db.fetch_one(query, (user_id,))
        if cart_data:
            return Cart(cart_data['cart_id'], user_id)
        return None

    def save_to_db(self):
        db = Database()
        query = "INSERT INTO Carts (user_id, created_date) VALUES (%s, NOW())"
        self.cart_id = db.execute_query(query, (self.user_id,))
        return self.cart_id

# Lớp chương trình khuyến mãi
class Promotion:
    def __init__(self, promotion_id, name, discount_value, start_date, end_date):
        self.promotion_id = promotion_id
        self.name = name
        self.discount_value = discount_value  # Phần trăm hoặc số tiền
        self.start_date = start_date
        self.end_date = end_date

    def is_active(self):
        now = datetime.now()
        return self.start_date <= now <= self.end_date

    @staticmethod
    def get_active_promotions():
        db = Database()
        query = """SELECT * FROM Promotions 
                   WHERE start_date <= NOW() AND end_date >= NOW()"""
        return db.fetch_all(query)

    @staticmethod
    def get_promotion_by_id(promotion_id):
        db = Database()
        query = "SELECT * FROM Promotions WHERE promotion_id = %s"
        return db.fetch_one(query, (promotion_id,))

# Lớp đặt bàn
class Reservation:
    def __init__(self, reservation_id, user_id, table_id, reservation_time, guest_count):
        self.reservation_id = reservation_id
        self.user_id = user_id
        self.table_id = table_id
        self.reservation_time = reservation_time
        self.guest_count = guest_count
        self.status = "Pending"

    def confirm_reservation(self):
        db = Database()
        query = "UPDATE Reservations SET status = 'Confirmed' WHERE reservation_id = %s"
        db.execute_query(query, (self.reservation_id,))
        self.status = "Confirmed"

    def cancel_reservation(self):
        db = Database()
        query = "UPDATE Reservations SET status = 'Cancelled' WHERE reservation_id = %s"
        db.execute_query(query, (self.reservation_id,))
        self.status = "Cancelled"

    def save_to_db(self):
        db = Database()
        query = """INSERT INTO Reservations (reservation_time, guest_count, user_id, table_id) 
                   VALUES (%s, %s, %s, %s)"""
        return db.execute_query(query, (self.reservation_time, self.guest_count, self.user_id, self.table_id))

    @staticmethod
    def get_reservations_by_user(user_id):
        db = Database()
        query = "SELECT * FROM Reservations WHERE user_id = %s ORDER BY reservation_time DESC"
        return db.fetch_all(query, (user_id,))

    @staticmethod
    def get_reservations_by_table(table_id):
        db = Database()
        query = "SELECT * FROM Reservations WHERE table_id = %s AND status = 'Confirmed' ORDER BY reservation_time"
        return db.fetch_all(query, (table_id,))