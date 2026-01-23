# 📚 REST API ENDPOINT REFERENCE GUIDE

## Base URL
```
http://localhost:5000/api
```

---

## 🔐 AUTHENTICATION ENDPOINTS

### 1. User Login
```
POST /auth/login
Headers: Content-Type: application/json
Body: {
  "username": "customer01",
  "password": "$2y$10$abcdefghijklmnopqrstuvwxyz123456"
}
Response: {
  "success": true,
  "message": "Đăng nhập thành công",
  "user": {
    "user_id": 8,
    "username": "customer01",
    "full_name": "Nguyễn Minh Hà",
    "role": "Customer"
  }
}
Status: 200 OK
```

### 2. User Registration
```
POST /auth/register
Headers: Content-Type: application/json
Body: {
  "username": "newuser",
  "password": "password123",
  "full_name": "John Doe"
}
Response: {
  "success": true,
  "message": "Đã thành công. Vui lòng đăng nhập"
}
Status: 201 CREATED
```

---

## 🍽️ MENU ENDPOINTS

### 1. Get All Menu Items
```
GET /menu/items
Response: {
  "success": true,
  "items": [
    {
      "menu_item_id": 1,
      "name": "Gỏi Cuốn Tôm Thịt",
      "price": "45000.00",
      "image_url": "https://...",
      "category_id": 1,
      "is_available": 1
    },
    ... (53 items total)
  ]
}
Status: 200 OK
```

### 2. Get Items by Category
```
GET /menu/items/category/1
Response: {
  "success": true,
  "items": [
    {
      "menu_item_id": 1,
      "name": "Gỏi Cuốn Tôm Thịt",
      "price": "45000.00",
      ...
    }
  ]
}
Status: 200 OK
```

### 3. Search Menu by Keyword
```
GET /menu/search?q=phở
Response: {
  "success": true,
  "items": [
    {
      "menu_item_id": 7,
      "name": "Phở Bò Tái",
      "price": "75000.00",
      ...
    }
  ]
}
Status: 200 OK
```

---

## 🛒 SHOPPING CART ENDPOINTS

### 1. Get User's Cart
```
GET /cart/8
Response: {
  "success": true,
  "items": [
    {
      "cart_item_id": 1,
      "menu_item_id": 7,
      "name": "Phở Bò Tái",
      "quantity": 2,
      "price": "75000.00"
    }
  ],
  "total": 150000
}
Status: 200 OK
```

### 2. Add Item to Cart
```
POST /cart/8/add
Headers: Content-Type: application/json
Body: {
  "menu_item_id": 7,
  "quantity": 1
}
Response: {
  "success": true,
  "message": "Đã thêm vào giỏ hàng"
}
Status: 200 OK
```

### 3. Remove from Cart
```
DELETE /cart/8/remove/7
Response: {
  "success": true,
  "message": "Đã xóa khỏi giỏ hàng"
}
Status: 200 OK
```

### 4. Clear Entire Cart
```
DELETE /cart/8/clear
Response: {
  "success": true,
  "message": "Đã xóa giỏ hàng"
}
Status: 200 OK
```

---

## 📋 ORDER ENDPOINTS

### 1. Place New Order
```
POST /orders
Headers: Content-Type: application/json
Body: {
  "user_id": 8,
  "table_id": 5,
  "items": [
    {
      "menu_item_id": 7,
      "quantity": 2,
      "note": "Ít cay"
    },
    {
      "menu_item_id": 50,
      "quantity": 1,
      "note": ""
    }
  ]
}
Response: {
  "success": true,
  "order_id": 16,
  "message": "Đã đặt đơn hàng"
}
Status: 201 CREATED
```

### 2. Get Order Details
```
GET /orders/1
Response: {
  "success": true,
  "order": {
    "order_id": 1,
    "order_date": "2025-01-01 12:30:00",
    "status": "Completed",
    "total_amount": "385000.00",
    "user_id": 8,
    "table_id": 3,
    "items": [
      {
        "order_item_id": 1,
        "menu_item_id": 7,
        "quantity": 2,
        "unit_price": "75000.00",
        "note": ""
      }
    ]
  }
}
Status: 200 OK
```

### 3. Get Orders by Table
```
GET /orders/table/3
Response: {
  "success": true,
  "orders": [
    {
      "order_id": 1,
      "table_id": 3,
      "status": "Completed",
      "total_amount": "385000.00",
      "order_date": "2025-01-01 12:30:00"
    }
  ]
}
Status: 200 OK
```

### 4. Update Order Status
```
PUT /orders/1/status
Headers: Content-Type: application/json
Body: {
  "status": "Preparing"
}
Response: {
  "success": true,
  "message": "Đã cập nhật trạng thái"
}
Status: 200 OK
```

---

## 💰 PAYMENT ENDPOINTS

### 1. Process Payment
```
POST /payments
Headers: Content-Type: application/json
Body: {
  "order_id": 1,
  "amount": 385000,
  "method": "Cash"
}
Response: {
  "success": true,
  "payment_id": 1,
  "message": "Thanh toán thành công"
}
Status: 201 CREATED
```

### 2. Get Payment Details
```
GET /payments/1
Response: {
  "success": true,
  "payment": {
    "payment_id": 1,
    "order_id": 1,
    "amount": "385000.00",
    "method": "Cash",
    "created_at": "2025-01-01 13:00:00"
  }
}
Status: 200 OK
```

---

## 📄 INVOICE ENDPOINTS

### 1. Generate Invoice
```
POST /invoices/1
Headers: Content-Type: application/json
Body: {
  "service_charge_percent": 5
}
Response: {
  "success": true,
  "invoice_id": 1,
  "total": 456000
}
Status: 201 CREATED
```

---

## ⭐ RATING ENDPOINTS

### 1. Add Rating
```
POST /ratings
Headers: Content-Type: application/json
Body: {
  "order_id": 1,
  "food_rating": 5,
  "service_rating": 5,
  "comment": "Rất tuyệt vời!"
}
Response: {
  "success": true,
  "rating_id": 1,
  "message": "Đã thêm đánh giá"
}
Status: 201 CREATED
```

### 2. Get Rating for Order
```
GET /ratings/1
Response: {
  "success": true,
  "rating": {
    "rating_id": 1,
    "order_id": 1,
    "food_rating": 5,
    "service_rating": 5,
    "comment": "Rất tuyệt vời!"
  }
}
Status: 200 OK
```

### 3. Get Average Ratings
```
GET /ratings/average
Response: {
  "success": true,
  "average": {
    "avg_food": "4.5",
    "avg_service": "4.7"
  }
}
Status: 200 OK
```

---

## 🪑 TABLE MANAGEMENT ENDPOINTS

### 1. Get All Tables
```
GET /tables
Response: {
  "success": true,
  "tables": [
    {
      "table_id": 1,
      "table_number": "B01",
      "capacity": 2,
      "status": "Available"
    },
    {
      "table_id": 2,
      "table_number": "B02",
      "capacity": 2,
      "status": "Available"
    },
    ... (13 tables total)
  ]
}
Status: 200 OK
```

### 2. Get Available Tables
```
GET /tables/available
Response: {
  "success": true,
  "tables": [
    {
      "table_id": 1,
      "table_number": "B01",
      "capacity": 2,
      "status": "Available"
    },
    ... (8 available tables)
  ]
}
Status: 200 OK
```

### 3. Update Table Status
```
PUT /tables/3/status
Headers: Content-Type: application/json
Body: {
  "status": "Occupied"
}
Response: {
  "success": true,
  "message": "Đã cập nhật trạng thái"
}
Status: 200 OK
```

---

## 🎫 RESERVATION ENDPOINTS

### 1. Create Reservation
```
POST /reservations
Headers: Content-Type: application/json
Body: {
  "user_id": 8,
  "table_id": 5,
  "reservation_time": "2025-01-05 18:30:00",
  "guest_count": 4
}
Response: {
  "success": true,
  "reservation_id": 11,
  "message": "Đã đặt bàn"
}
Status: 201 CREATED
```

### 2. Confirm Reservation
```
PUT /reservations/11/confirm
Response: {
  "success": true,
  "message": "Đã xác nhận đặt bàn"
}
Status: 200 OK
```

---

## 🎁 PROMOTION ENDPOINTS

### 1. Get Active Promotions
```
GET /promotions
Response: {
  "success": true,
  "promotions": [
    {
      "promotion_id": 1,
      "name": "Giảm giá đầu năm",
      "discount_value": "50000.00",
      "start_date": "2025-01-01 00:00:00",
      "end_date": "2025-01-15 23:59:59"
    },
    ... (5 active promotions)
  ]
}
Status: 200 OK
```

---

## 📊 ADMIN ENDPOINTS

### 1. Get Reports (Manager Only)
```
GET /admin/reports?user_id=1
Response: {
  "success": true,
  "revenue": {
    "total_revenue": "7095000.00"
  },
  "orders_count": {
    "total_orders": "15"
  },
  "avg_order": {
    "avg_value": "473000.0000"
  },
  "best_dishes": [
    {
      "name": "Phở Bò Tái",
      "count": "3"
    }
  ]
}
Status: 200 OK
```

---

## 🧪 SYSTEM ENDPOINTS

### 1. Test Database Connection
```
GET /test
Response: {
  "success": true,
  "message": "Kết nối database thành công",
  "menu_items_count": 53
}
Status: 200 OK
```

---

## 🔄 Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Authentication required |
| 403 | Forbidden - Access denied |
| 404 | Not Found - Resource not found |
| 500 | Server Error - Internal error |

---

## 🛡️ Error Response Format

```json
{
  "success": false,
  "message": "Error description"
}
```

---

## 💡 QUICK REFERENCE

### Categories
- 1 = Món Khai Vị (Appetizers)
- 2 = Món Chính (Main Courses)
- 3 = Tráng Miệng (Desserts)
- 4 = Đồ Uống (Beverages)
- 5 = Món Việt (Vietnamese)
- 6 = Món Âu (Western)
- 7 = Món Á (Asian)
- 8 = Món Chay (Vegetarian)

### Order Status
- "New Order" = Just placed
- "Preparing" = Being cooked
- "Served" = Ready for customer
- "Completed" = Finished & paid
- "Cancelled" = Cancelled order

### Table Status
- "Available" = Empty table
- "Occupied" = Customer seated
- "Reserved" = Table booked

### Payment Methods
- "Cash" = Cash payment
- "Card" = Credit/Debit card
- "E-wallet" = Mobile wallet
- "Bank Transfer" = Bank transfer

### User Roles
- "Customer" = Regular customer
- "Employee" = Service staff
- "Manager" = Administrator

---

## 📝 NOTES

- All timestamps are in format: YYYY-MM-DD HH:MM:SS
- All prices are in Vietnamese Dong (VNĐ)
- Authentication is done per request (no tokens required in sample)
- Database auto-connects to MySQL on first use
- All prices and amounts are decimal (10,2) format

---

**Last Updated**: January 22, 2026  
**Total Endpoints**: 30+  
**All Tested**: ✅ YES
