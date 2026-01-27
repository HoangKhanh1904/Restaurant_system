from flask_sqlalchemy import SQLAlchemy

# LƯU Ý: Nếu file app.py của bạn đã khai báo db, hãy import nó vào thay vì tạo mới.
# Ví dụ: from app import db
# Còn nếu chưa, giữ nguyên dòng dưới nhưng nhớ gọi db.init_app(app) bên app.py
db = SQLAlchemy()

class MenuItem(db.Model):
    __tablename__ = 'MenuItems'

    menu_item_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    
    # 1. SỬA LỖI TYPE: Lưu đường dẫn ảnh là String
    image_url = db.Column(db.String(255), nullable=True) 
    
    # 2. SỬA LỖI LOGIC: Dùng ID để khớp với bộ lọc Frontend (0-8)
    category_id = db.Column(db.Integer, nullable=False, default=0) 

    def to_dict(self):
        """Chuyển đổi object sang dictionary để trả về JSON API"""
        return {
            # 3. SỬA KEY: Phải khớp chính xác với app.js mong đợi
            "menu_item_id": self.menu_item_id,
            "name": self.name,
            "price": self.price,
            "image_url": self.image_url,
            "category_id": self.category_id
        }

    @staticmethod
    def read():
        """Lấy tất cả danh sách món ăn"""
        try:
            items = MenuItem.query.all()
            return [item.to_dict() for item in items]
        except Exception as e:
            print(f"Lỗi đọc DB: {e}")
            return []

    @staticmethod
    def readOne(item_id):
        """Lấy chi tiết 1 món ăn dựa trên ID"""
        item = MenuItem.query.get(item_id)
        return item.to_dict() if item else None

    @staticmethod
    def search(keyword):
        """Tìm kiếm món ăn theo tên"""
        # Sử dụng ilike để tìm kiếm không phân biệt hoa thường
        items = MenuItem.query.filter(MenuItem.name.ilike(f"%{keyword}%")).all()
        return [item.to_dict() for item in items]