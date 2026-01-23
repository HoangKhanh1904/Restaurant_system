# Settings System Documentation

## Tổng Quan

Hệ thống Cài Đặt cho phép quản lý toàn bộ các cấu hình của nhà hàng, từ thông tin cơ bản, quản lý bàn ăn, nhân viên, đến bảo mật và sao lưu dữ liệu.

## Tính Năng Chính

### 1. Quản Lý Hồ Sơ Người Dùng (Profile Management)

**Vị trí**: `settings.html` - Tab "Hồ Sơ"

**Chức năng**:
- Xem và cập nhật thông tin cá nhân
- Đổi ảnh đại diện
- Quản lý email, số điện thoại
- Cập nhật chức vụ

**Dữ liệu**:
```json
{
  "username": "admin",
  "fullname": "Admin User",
  "email": "admin@restaurant.com",
  "phone": "0123456789",
  "position": "Quản lý nhà hàng",
  "role": "manager",
  "avatar": "avatar.jpg"
}
```

**API**: `POST /api/settings.php?action=profile`

---

### 2. Quản Lý Thông Tin Nhà Hàng (Restaurant Settings)

**Vị trí**: `settings.html` - Tab "Nhà Hàng"

**Chức năng**:
- Cập nhật tên nhà hàng
- Quản lý thông tin liên hệ (điện thoại, địa chỉ)
- Cấu hình giờ mở/đóng cửa
- Thiết lập thuế VAT
- Thiết lập phí dịch vụ
- Thêm mô tả nhà hàng

**Dữ liệu**:
```json
{
  "name": "Nhà Hàng Phở Nổi Tiếng",
  "phone": "0123456789",
  "address": "123 Đường ABC, Quận 1",
  "email": "contact@restaurant.com",
  "openingTime": "06:00",
  "closingTime": "23:00",
  "vatRate": 10,
  "serviceFee": 5,
  "description": "Nhà hàng ẩm thực Việt"
}
```

**API**: `PUT /api/settings.php?action=restaurant`

---

### 3. Quản Lý Bàn Ăn (Table Management)

**Vị trí**: `settings.html` - Tab "Bàn Ăn"

**Chức năng**:
- Tạo bàn ăn mới
- Xem danh sách tất cả bàn
- Cập nhật thông tin bàn
- Xóa bàn
- Cấu hình sức chứa tối đa
- Cấu hình tên tiền tố bàn

**Trạng Thái Bàn**:
- `available`: Bàn trống
- `occupied`: Đang có khách
- `reserved`: Đã đặt trước

**Dữ liệu Bàn**:
```json
{
  "id": 1,
  "name": "Bàn 1",
  "status": "available",
  "capacity": 6,
  "currentGuests": 0,
  "createdAt": "2025-01-01"
}
```

**API**:
- `GET /api/settings.php?action=tables` - Lấy danh sách bàn
- `POST /api/settings.php?action=tables` - Tạo bàn mới
- `PUT /api/settings.php?action=tables` - Cập nhật bàn
- `DELETE /api/settings.php?action=tables&id=1` - Xóa bàn

---

### 4. Cấu Hình Bàn Ăn (Table Configuration)

**Vị trí**: `settings.html` - Tab "Bàn Ăn" (phần Cấu Hình)

**Chức năng**:
- Cấu hình sức chứa mặc định cho tất cả bàn
- Cấu hình tên tiền tố (VD: "Bàn", "Table", "T")
- Cấu hình trạng thái mặc định

**Dữ liệu**:
```json
{
  "capacity": 6,
  "prefix": "Bàn",
  "defaultStatus": "available"
}
```

**API**: `PUT /api/settings.php?action=table-config`

---

### 5. Quản Lý Nhân Viên (Staff Management)

**Vị trí**: `settings.html` - Tab "Nhân Viên"

**Chức năng**:
- Xem danh sách tất cả nhân viên
- Thêm nhân viên mới
- Cập nhật thông tin nhân viên
- Xóa nhân viên
- Phân công vai trò

**Vai Trò**:
- `manager`: Quản lý (full access)
- `service_staff`: Nhân viên phục vụ (order placement, viewing, payment)
- `kitchen_staff`: Nhân viên bếp (order viewing and status update)

**Trạng Thái**:
- `active`: Hoạt động
- `inactive`: Không hoạt động

**Dữ liệu Nhân Viên**:
```json
{
  "id": 1,
  "name": "Nguyễn Văn A",
  "username": "staff1",
  "email": "staff1@restaurant.com",
  "phone": "0987654321",
  "role": "service_staff",
  "status": "active",
  "createdAt": "2025-01-01",
  "updatedAt": "2025-01-22"
}
```

**API**:
- `GET /api/settings.php?action=staff` - Lấy danh sách nhân viên
- `POST /api/settings.php?action=staff` - Thêm nhân viên
- `PUT /api/settings.php?action=staff` - Cập nhật nhân viên
- `DELETE /api/settings.php?action=staff&id=1` - Xóa nhân viên

---

### 6. Bảo Mật (Security)

**Vị trí**: `settings.html` - Tab "Bảo Mật"

#### 6.1 Đổi Mật Khẩu
**Chức năng**:
- Nhập mật khẩu hiện tại
- Nhập mật khẩu mới (tối thiểu 8 ký tự, chứa chữ và số)
- Xác nhận mật khẩu mới

**Yêu Cầu**:
- Mật khẩu tối thiểu 8 ký tự
- Bao gồm chữ hoa, chữ thường, số
- Phải xác nhận trùng khớp

**API**: `POST /api/settings.php?action=change-password`

```json
{
  "currentPassword": "oldpass123",
  "newPassword": "newPass@123"
}
```

#### 6.2 Bảo Mật Tài Khoản
- Đăng xuất tất cả các phiên
- Xóa tài khoản vĩnh viễn

---

### 7. Hệ Thống (System)

**Vị trí**: `settings.html` - Tab "Hệ Thống"

#### 7.1 Thông Tin Hệ Thống
- Phiên bản ứng dụng
- Trạng thái hệ thống
- Thời gian cập nhật lần cuối
- Loại cơ sở dữ liệu

#### 7.2 Dữ Liệu & Sao Lưu
**Chức năng**:
- Bật/Tắt sao lưu tự động (hàng ngày lúc 00:00)
- Tạo sao lưu ngay
- Tải xuống sao lưu
- Khôi phục từ sao lưu
- Xem dung lượng sao lưu hiện tại

**API**:
- `POST /api/settings.php?action=backup` - Tạo sao lưu
- `GET /api/settings.php?action=backup` - Lấy danh sách sao lưu
- `DELETE /api/settings.php?action=backup&id=1` - Xóa sao lưu

#### 7.3 Công Cụ Bảo Trì
- Xóa bộ nhớ đệm
- Xuất báo cáo lỗi
- Kiểm tra cập nhật
- Đặt lại cài đặt mặc định

---

## Luồng Hoạt Động

### Luồng Đăng Nhập
```
1. User truy cập login.html
2. Nhập username và password
3. Hệ thống xác thực và tạo token
4. Redirect đến dashboard.html
5. Dashboard hiển thị user info từ localStorage
```

### Luồng Quên Mật Khẩu
```
1. User nhập email/username
2. Hệ thống gửi code xác nhận
3. User nhập code
4. User nhập mật khẩu mới
5. Hệ thống cập nhật mật khẩu
6. Redirect về login
```

### Luồng Cài Đặt
```
1. User truy cập settings.html
2. Chọn tab cài đặt
3. Cập nhật thông tin
4. Click "Lưu thay đổi"
5. Hệ thống lưu vào localStorage hoặc API
6. Hiển thị thông báo thành công
```

---

## Bộ Nhớ Local Storage

Các dữ liệu được lưu trong localStorage:

```javascript
// User information
localStorage.getItem('user')
// {
//   username: "admin",
//   fullname: "Admin User",
//   role: "manager",
//   email: "admin@restaurant.com",
//   phone: "0123456789",
//   position: "Quản lý nhà hàng"
// }

// Auth token
localStorage.getItem('token')
// "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

// Restaurant info
localStorage.getItem('restaurant')
// {
//   name: "Nhà Hàng Phở Nổi Tiếng",
//   phone: "0123456789",
//   address: "123 Đường ABC, Quận 1",
//   openingTime: "06:00",
//   closingTime: "23:00",
//   vatRate: 10,
//   serviceFee: 5
// }

// Tables
localStorage.getItem('tables')
// [
//   { id: 1, name: "Bàn 1", status: "available", capacity: 6 },
//   { id: 2, name: "Bàn 2", status: "occupied", capacity: 6 }
// ]

// Table configuration
localStorage.getItem('tableConfig')
// { capacity: 6, prefix: "Bàn" }
```

---

## Các Tab Cài Đặt

| Tab | Chức Năng | API |
|-----|----------|-----|
| Hồ Sơ | Quản lý hồ sơ người dùng | `/api/settings.php?action=profile` |
| Nhà Hàng | Quản lý thông tin nhà hàng | `/api/settings.php?action=restaurant` |
| Bàn Ăn | Quản lý bàn, cấu hình bàn | `/api/settings.php?action=tables` |
| Nhân Viên | Quản lý danh sách nhân viên | `/api/settings.php?action=staff` |
| Bảo Mật | Đổi mật khẩu, bảo mật tài khoản | `/api/settings.php?action=change-password` |
| Hệ Thống | Thông tin hệ thống, sao lưu, công cụ | `/api/settings.php?action=backup` |

---

## Giao Diện Đăng Nhập (login.html)

**Cấu Trúc**:
- Header: Logo + Tên hệ thống
- Form: Username, Password
- Divider: "hoặc"
- Footer: Quên mật khẩu (trái), Đăng ký (phải)

**Tính Năng**:
- Xác thực người dùng
- Lưu token vào localStorage
- Redirect đến dashboard sau khi đăng nhập thành công
- Hiển thị lỗi nếu xác thực thất bại

---

## Giao Diện Cài Đặt (settings.html)

**Cấu Trúc**:
- Header: Tiêu đề + Nút quay lại + Nút đăng xuất
- Navigation Tabs: 6 tab chính
- Content Area: Nội dung các tab

**Phong Cách**:
- Gradient header (667eea to 764ba2)
- White card containers
- Blue primary buttons
- Responsive design

---

## Thông Báo (Alerts)

```javascript
showAlert(message, type)
// type: 'success', 'error', 'warning', 'info'
```

Các loại thông báo:
- ✅ Success (xanh lá)
- ❌ Error (đỏ)
- ⚠️ Warning (vàng)
- ℹ️ Info (xanh dương)

---

## Hướng Dẫn Mở Rộng

### Thêm Tab Cài Đặt Mới

1. Thêm button tab mới vào phần `<!-- Tabs Navigation -->`
2. Tạo `<div id="[name]-tab" class="tab-content">` mới
3. Thêm hàm `switchTab('[name]')` nếu cần
4. Thêm API endpoint tương ứng

### Thêm Form Mới

1. Tạo `<div class="settings-card">`
2. Thêm title với icon
3. Tạo form fields
4. Thêm nút save/cancel
5. Viết hàm JavaScript xử lý

---

## Bảo Mật

- Mật khẩu được mã hóa SHA-256 trước khi gửi lên server
- Token JWT được lưu trong localStorage
- Tự động logout sau 30 phút không hoạt động
- HTTPS bắt buộc trong production
- CSRF protection cần được triển khai

---

## Tương Lai

Các tính năng sắp được thêm:
- [ ] Multi-language support (Tiếng Anh)
- [ ] Dark mode
- [ ] Export cài đặt
- [ ] Import cài đặt
- [ ] Advanced analytics
- [ ] Role-based permissions management
- [ ] Audit log
