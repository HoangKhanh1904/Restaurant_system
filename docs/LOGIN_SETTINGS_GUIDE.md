# Hướng Dẫn Sử Dụng Hệ Thống Đăng Nhập & Cài Đặt

## 📋 Nội Dung

1. [Đăng Nhập](#đăng-nhập)
2. [Đăng Ký](#đăng-ký)
3. [Quên Mật Khẩu](#quên-mật-khẩu)
4. [Cài Đặt Hệ Thống](#cài-đặt-hệ-thống)
5. [Quản Lý Bàn Ăn](#quản-lý-bàn-ăn)
6. [Quản Lý Nhân Viên](#quản-lý-nhân-viên)

---

## Đăng Nhập

### Bước 1: Truy cập trang đăng nhập
```
http://localhost/login.html
```

### Bước 2: Nhập thông tin
- **Tên đăng nhập**: VD: `admin`
- **Mật khẩu**: VD: `admin123`

### Bước 3: Nhấn "Đăng Nhập"
- Hệ thống sẽ xác thực thông tin
- Nếu thành công, bạn sẽ được chuyển đến Dashboard
- Nếu thất bại, sẽ hiển thị thông báo lỗi

### Lưu Ý
- Mật khẩu phải có ít nhất 6 ký tự
- Tên đăng nhập không phân biệt hoa/thường
- Nếu quên mật khẩu, nhấn **"Quên mật khẩu?"**
- Nếu chưa có tài khoản, nhấn **"Đăng ký ngay"**

---

## Đăng Ký

### Bước 1: Truy cập trang đăng ký
```
http://localhost/register.html
```

### Bước 2: Điền thông tin
- **Họ tên**: VD: `Nguyễn Văn A`
- **Tên đăng nhập**: VD: `staff1`
- **Email**: VD: `staff1@restaurant.com`
- **Mật khẩu**: Tối thiểu 6 ký tự
- **Xác nhận mật khẩu**: Phải trùng khớp với mật khẩu trên

### Bước 3: Nhấn "Đăng Ký"
- Kiểm tra tính hợp lệ của thông tin
- Nếu thành công, sẽ có thông báo xác nhận
- Bạn sẽ được chuyển về trang đăng nhập
- Đăng nhập với tài khoản vừa tạo

### Yêu Cầu
- Email không được trùng với email hiện có
- Tên đăng nhập không được trùng
- Mật khẩu phải trùng khớp
- Tất cả trường đều bắt buộc

---

## Quên Mật Khẩu

### Bước 1: Truy cập trang quên mật khẩu
```
http://localhost/forgot-password.html
```

### Bước 2: Nhập Email hoặc Tên Đăng Nhập
- VD: `admin@restaurant.com` hoặc `admin`
- Nhấn "Tiếp tục"

### Bước 3: Xác Nhận Mã Code
- Kiểm tra email để lấy mã xác nhận
- Nhập mã vào form
- Nhấn "Xác nhận"

### Bước 4: Đặt Mật Khẩu Mới
- Nhập mật khẩu mới (tối thiểu 6 ký tự)
- Xác nhận mật khẩu mới
- Nhấn "Lưu Mật Khẩu Mới"

### Bước 5: Đăng Nhập Lại
- Sau khi thành công, bạn sẽ được chuyển về trang đăng nhập
- Đăng nhập với mật khẩu mới

---

## Cài Đặt Hệ Thống

### Truy cập Cài Đặt
1. Đăng nhập vào Dashboard
2. Nhấn vào **"Cài Đặt"** ở menu bên trái
3. Hoặc nhấn biểu tượng cài đặt trên thanh trên cùng

---

## Hồ Sơ Người Dùng

### Cập Nhật Thông Tin Cá Nhân
1. Vào tab **"Hồ Sơ"** trong Cài Đặt
2. Cập nhật thông tin:
   - Tên đầy đủ
   - Email
   - Số điện thoại
   - Chức vụ
3. Nhấn **"Lưu thay đổi"**

### Đổi Ảnh Đại Diện
1. Nhấn nút **"Đổi ảnh đại diện"**
2. Chọn ảnh (JPG, PNG, max 5MB)
3. Ảnh sẽ được cập nhật ngay lập tức

---

## Thông Tin Nhà Hàng

### Cập Nhật Thông Tin Nhà Hàng
1. Vào tab **"Nhà Hàng"** trong Cài Đặt
2. Cập nhật:
   - **Tên nhà hàng**: VD: `Nhà Hàng Phở Nổi Tiếng`
   - **Điện thoại**: VD: `0123456789`
   - **Địa chỉ**: VD: `123 Đường ABC, Quận 1`
   - **Giờ mở cửa**: VD: `06:00`
   - **Giờ đóng cửa**: VD: `23:00`
   - **Thuế VAT %**: VD: `10`
   - **Phí dịch vụ %**: VD: `5`
   - **Mô tả**: Các thông tin bổ sung
3. Nhấn **"Lưu thay đổi"**

---

## Quản Lý Bàn Ăn

### Tạo Bàn Mới
1. Vào tab **"Bàn Ăn"** trong Cài Đặt
2. Nhập số lượng bàn (VD: `20`)
3. Nhấn nút **"Tạo bàn"**
4. Hệ thống sẽ tạo 20 bàn với tên "Bàn 1" đến "Bàn 20"

### Xem Danh Sách Bàn
- Danh sách bàn được hiển thị dưới dạng grid
- Màu sắc cho biết trạng thái:
  - 🟢 **Xanh**: Bàn trống (Available)
  - 🔴 **Đỏ**: Bàn đang dùng (Occupied)
  - 🟡 **Vàng**: Bàn đặt trước (Reserved)

### Cấu Hình Bàn
1. Nhập **Sức chứa tối đa** (VD: `6`)
2. Nhập **Tên tiền tố bàn** (VD: `Bàn`)
3. Nhấn **"Lưu cấu hình"**

---

## Quản Lý Nhân Viên

### Thêm Nhân Viên
1. Vào tab **"Nhân Viên"** trong Cài Đặt
2. Nhấn nút **"Thêm nhân viên"**
3. Điền thông tin:
   - Tên nhân viên
   - Tên đăng nhập
   - Email
   - Số điện thoại
   - Vai trò (Quản lý, Nhân viên phục vụ, Nhân viên bếp)
   - Mật khẩu tạm thời
4. Nhấn **"Thêm"**

### Vai Trò Nhân Viên
- **Quản lý** (Manager): Quyền full access
- **Nhân viên phục vụ** (Service Staff): Xem menu, tạo order, thanh toán
- **Nhân viên bếp** (Kitchen Staff): Xem order, cập nhật trạng thái

### Chỉnh Sửa Nhân Viên
1. Tìm nhân viên trong danh sách
2. Nhấn biểu tượng **"Chỉnh sửa"**
3. Cập nhật thông tin
4. Nhấn **"Lưu"**

### Xóa Nhân Viên
1. Tìm nhân viên trong danh sách
2. Nhấn biểu tượng **"Xóa"**
3. Xác nhận xóa

---

## Bảo Mật

### Đổi Mật Khẩu
1. Vào tab **"Bảo Mật"** trong Cài Đặt
2. Nhập:
   - **Mật khẩu hiện tại**: Mật khẩu đang dùng
   - **Mật khẩu mới**: Tối thiểu 8 ký tự, chứa chữ và số
   - **Xác nhận mật khẩu**: Trùng khớp với mật khẩu mới
3. Nhấn **"Đổi mật khẩu"**

### Yêu Cầu Mật Khẩu Mới
- Tối thiểu 8 ký tự
- Chứa ít nhất 1 chữ hoa
- Chứa ít nhất 1 chữ thường
- Chứa ít nhất 1 số

### Đăng Xuất Tất Cả Phiên
1. Nhấn nút **"Đăng xuất"** trong phần "Bảo Mật Tài Khoản"
2. Bạn sẽ bị đăng xuất khỏi tất cả các thiết bị
3. Cần đăng nhập lại

---

## Hệ Thống

### Thông Tin Hệ Thống
- Xem phiên bản ứng dụng
- Xem trạng thái hoạt động
- Xem thời gian cập nhật cuối

### Sao Lưu Dữ Liệu
1. Vào tab **"Hệ Thống"**
2. Bật **"Sao lưu tự động"** nếu muốn sao lưu hàng ngày lúc 00:00
3. Nhấn **"Sao lưu"** để tạo sao lưu ngay

### Tải Xuống Sao Lưu
1. Nhấn **"Tải xuống sao lưu"**
2. Chọn sao lưu muốn tải
3. File sẽ được tải xuống máy

### Khôi Phục Dữ Liệu
1. Nhấn **"Khôi phục"**
2. Chọn file sao lưu
3. Xác nhận khôi phục
4. Hệ thống sẽ khôi phục dữ liệu từ sao lưu

---

## Thông Báo

### Loại Thông Báo
- ✅ **Thành công**: Thao tác hoàn thành
- ❌ **Lỗi**: Có vấn đề xảy ra
- ⚠️ **Cảnh báo**: Cần chú ý
- ℹ️ **Thông tin**: Thông báo thông thường

Thông báo sẽ tự động biến mất sau 4 giây.

---

## Mẹo & Thủ Thuật

### Khôi Phục Cài Đặt
Nếu bạn muốn khôi phục về cài đặt mặc định:
1. Vào tab **"Hệ Thống"**
2. Nhấn **"Đặt lại cài đặt mặc định"**
3. Xác nhận

### Xóa Bộ Nhớ Đệm
Nếu hệ thống chạy chậm:
1. Vào tab **"Hệ Thống"**
2. Nhấn **"Xóa bộ nhớ đệm"**
3. Làm mới trang (F5)

### Kiểm Tra Cập Nhật
1. Vào tab **"Hệ Thống"**
2. Nhấn **"Kiểm tra cập nhật"**
3. Nếu có cập nhật, chọn **"Cập nhật"**

---

## Khắc Phục Sự Cố

### Không Thể Đăng Nhập
- [ ] Kiểm tra kết nối internet
- [ ] Xác nhận tên đăng nhập chính xác
- [ ] Xác nhận mật khẩu chính xác
- [ ] Thử xóa cache browser (Ctrl+Shift+Delete)
- [ ] Thử đăng nhập lại

### Mất Thông Tin Cài Đặt
- [ ] Kiểm tra localStorage browser
- [ ] Khôi phục từ sao lưu
- [ ] Liên hệ quản trị viên

### Không Thể Tạo Bàn
- [ ] Nhập số lượng hợp lệ (1-100)
- [ ] Kiểm tra kết nối internet
- [ ] Thử làm mới trang
- [ ] Xóa cache và thử lại

### Mật Khẩu Mới Không Được Chấp Nhận
- [ ] Kiểm tra độ dài (tối thiểu 8 ký tự)
- [ ] Kiểm tra có chữ hoa, chữ thường, số
- [ ] Kiểm tra xác nhận mật khẩu trùng khớp
- [ ] Thử xóa khoảng trắng thừa

---

## Liên Hệ Hỗ Trợ

Nếu bạn gặp vấn đề:
1. Kiểm tra tài liệu này
2. Liên hệ quản trị viên hệ thống
3. Gửi báo cáo lỗi: Vào **Hệ Thống** > **Xuất báo cáo lỗi**

---

**Phiên bản**: 1.0.0  
**Cập nhật**: 22/01/2026  
**Trạng thái**: Hoạt động bình thường ✅
