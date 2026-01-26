from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class MenuItem(db.Model):
    __tablename__ = 'MenuItems'

    menu_item_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.PNG, nullable=True)
    category = db.Column(db.String(50))

    def to_dict(self):
        """Chuyển đổi object sang dictionary để trả về JSON API"""
        return {
            "id": self.menu_item_id,
            "name": self.name,
            "price": self.price,
            "image_url": self.image_url,
            "category": self.category
        }

    @staticmethod
    def read():
        """Lấy tất cả danh sách món ăn"""
        items = MenuItem.query.all()
        return [item.to_dict() for item in items]

    @staticmethod
    def readOne(item_id):
        """Lấy chi tiết 1 món ăn dựa trên ID"""
        item = MenuItem.query.get(item_id)
        return item.to_dict() if item else None

    @staticmethod
    def search(keyword):
        """Tìm kiếm món ăn theo tên"""
        # Sử dụng LIKE trong SQL để tìm kiếm gần đúng
        items = MenuItem.query.filter(MenuItem.name.contains(keyword)).all()
        return [item.to_dict() for item in items]