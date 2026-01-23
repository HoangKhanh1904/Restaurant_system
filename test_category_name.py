import sys
sys.path.insert(0, 'c:\\Restaurant_system')
import os
os.environ['DB_HOST'] = 'localhost'
os.environ['DB_PORT'] = '3307'

from api.models.Restaurant import MenuItem

items = MenuItem.get_all_menu_items()
if items:
    print(f"Item 11: {items[10]}")
    print(f"Keys: {items[10].keys()}")
