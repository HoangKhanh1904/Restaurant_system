# Restaurant Order Management System - API Documentation

## System Overview
The Restaurant Order Management System is a full-stack application built with:
- **Backend**: Python Flask API (Port 5000)
- **Database**: MySQL 8.0 (Port 3307)
- **Frontend**: PHP/HTML (Port 8080)
- **Database Manager**: phpMyAdmin (Port 8081)

All services are containerized using Docker and can be started with `docker-compose up -d`

## Database
- Database Name: `restaurant_db`
- User: `root`
- Password: `root`
- Total Menu Items: 53
- Sample Orders: 15
- Sample Users: 17
- Sample Tables: 13

## API Endpoints

### Authentication Routes
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - Customer registration

### Menu Routes
- `GET /api/menu/items` - Get all menu items
- `GET /api/menu/items/category/<category_id>` - Get items by category
- `GET /api/search/q=<keyword>` - Search menu by name

### Cart Routes
- `GET /api/cart/<user_id>` - Get user's cart
- `POST /api/cart/<user_id>/add` - Add item to cart
- `DELETE /api/cart/<user_id>/remove/<menu_item_id>` - Remove from cart
- `DELETE /api/cart/<user_id>/clear` - Clear entire cart

### Order Routes
- `POST /api/orders` - Place new order
- `GET /api/orders/<order_id>` - Get order details
- `GET /api/orders/table/<table_id>` - Get table orders
- `PUT /api/orders/<order_id>/status` - Update order status

### Payment Routes
- `POST /api/payments` - Process payment
- `GET /api/payments/<order_id>` - Get payment details

### Invoice Routes
- `POST /api/invoices/<order_id>` - Generate invoice

### Rating Routes
- `POST /api/ratings` - Add food/service rating
- `GET /api/ratings/<order_id>` - Get rating for order
- `GET /api/ratings/average` - Get average ratings

### Table Routes
- `GET /api/tables` - Get all tables
- `GET /api/tables/available` - Get available tables
- `PUT /api/tables/<table_id>/status` - Update table status

### Reservation Routes
- `POST /api/reservations` - Create reservation
- `PUT /api/reservations/<reservation_id>/confirm` - Confirm reservation

### Promotion Routes
- `GET /api/promotions` - Get active promotions

### Admin Routes
- `GET /api/admin/reports?user_id=<user_id>` - Get revenue reports (Manager only)

### Test Route
- `GET /api/test` - Test database connection

## User Roles and Permissions

### Customer
- View menu
- Search/filter dishes
- Add to cart
- Place orders
- Rate meals
- View reservations

### Employee (Service Staff)
- Take customer orders
- View orders
- Process payments
- Manage tables

### Manager
- All Employee permissions
- View reports and analytics
- Manage menu items
- Manage staff
- Manage promotions
- Configure tables

## Key Features Implemented

### ✅ Menu Management
- 53 menu items across 8 categories
- Menu items include: appetizers, main courses, desserts, beverages
- Sorted by availability and category

### ✅ Order Management
- Complete order workflow (New → Preparing → Served → Completed)
- Order customization with special notes
- Multiple items per order with quantities
- Real-time order tracking

### ✅ Payment Processing
- Multiple payment methods (Cash, Card, E-wallet, Bank Transfer)
- Service charge and VAT calculation
- Invoice generation with all details
- Payment history tracking

### ✅ Table Management
- 13 tables with capacities ranging from 2 to 20 guests
- Real-time table status (Available, Occupied, Reserved)
- Table availability tracking

### ✅ Rating & Feedback
- Food quality rating (1-5 stars)
- Service quality rating (1-5 stars)
- Written comments
- Average rating calculation

### ✅ Reservation System
- Customer table reservations
- Reservation confirmation
- Reservation calendar integration

### ✅ Loyalty Program
- Customer loyalty points tracking
- Promotion management
- Special discounts for VIP customers

### ✅ Reporting & Analytics
- Total revenue reports
- Best-selling dishes
- Average order value
- Service performance metrics

## Sample Data Loaded
- 17 Users (2 Managers, 5 Employees, 10 Customers)
- 13 Tables (2-person to 20-person capacity)
- 53 Menu Items (8 categories)
- 15 Completed Orders with sample data
- 10 Ratings from customers
- 5 Active Promotions
- 10 Reservations

## Running the System

### Start Services
```bash
cd c:\Restaurant_system
docker-compose up -d
```

### Stop Services
```bash
docker-compose down
```

### View Logs
```bash
docker logs restaurant_api          # Flask API logs
docker logs restaurant_mysql        # MySQL logs
docker logs restaurant_web          # PHP Web server logs
docker logs restaurant_pma          # phpMyAdmin logs
```

### Access Services
- API: http://localhost:5000/
- Web: http://localhost:8080/
- phpMyAdmin: http://localhost:8081/

## Database Schema
- Users (17 records)
- Categories (8 records)
- MenuItems (53 records)
- Tables (13 records)
- Orders (15 records)
- OrderItems (54 records)
- Payments (10 records)
- Ratings (10 records)
- Carts (5 records)
- CartItems (14 records)
- Promotions (5 records)
- Reservations (10 records)
- Invoices (10 records)

## Status Summary
✅ All backend services running
✅ All API endpoints functional
✅ Database fully populated with sample data
✅ Authentication working
✅ Order management operational
✅ Payment processing ready
✅ Reporting system active
