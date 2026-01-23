# Cách Chạy Web Application

## 🚀 Cách 1: Click File (Dễ nhất)

1. **Mở File Explorer** → Vào thư mục `C:\Restaurant_system`
2. **Double-click `START.bat`** để chạy
3. Hai cửa sổ PowerShell sẽ mở:
   - Cửa sổ 1: Flask API (port 5000)
   - Cửa sổ 2: HTTP Server (port 8000)
4. **Mở trình duyệt** → Vào: **http://127.0.0.1:8000/login.html**

---

## 💻 Cách 2: Terminal Command

### Option A - PowerShell
```powershell
cd C:\Restaurant_system
powershell -ExecutionPolicy Bypass -File START.ps1
```

### Option B - Command Prompt
```cmd
cd C:\Restaurant_system
START.bat
```

---

## 🔑 Đăng nhập

Sau khi mở trang login, nhập:
- **Username:** `admin`
- **Password:** `admin123`

---

## 🎯 Các URLs chính

| Tính năng | URL |
|----------|-----|
| Login | http://127.0.0.1:8000/login.html |
| Dashboard | http://127.0.0.1:8000/dashboard.html |
| Settings | http://127.0.0.1:8000/settings.html |
| Register | http://127.0.0.1:8000/register.html |
| API Docs | http://localhost:5000/api/... |

---

## ⚙️ Servers

| Server | Port | URL |
|--------|------|-----|
| HTTP Server (Frontend) | 8000 | http://127.0.0.1:8000 |
| Flask API (Backend) | 5000 | http://localhost:5000 |

---

## 🛑 Dừng Application

1. **Đóng cửa sổ PowerShell** của Flask API
2. **Đóng cửa sổ PowerShell** của HTTP Server

hoặc

```powershell
taskkill /F /IM python.exe
```

---

## ❌ Nếu gặp lỗi

### "Module not found"
```powershell
pip install flask flask-cors mysql-connector-python
```

### "Port 5000 already in use"
```powershell
Get-NetTCPConnection -LocalPort 5000 | Stop-Process -Force
```

### "HTTP Server không chạy"
Kiểm tra port 8000:
```powershell
Get-NetTCPConnection -LocalPort 8000 | Stop-Process -Force
```

---

## 📝 Tệp quan trọng

```
c:\Restaurant_system\
├── START.bat              ← Click để chạy (Windows)
├── START.ps1              ← Script PowerShell
├── login.html             ← Trang login
├── dashboard.html         ← Dashboard
├── settings.html          ← Cài đặt
├── api/
│   ├── main.py            ← Flask API server
│   └── database.py        ← Database config
└── index.html             ← Trang chủ
```

---

## ✅ Kiểm tra xem servers chạy không

```powershell
# Kiểm tra port 5000 (Flask)
netstat -ano | findstr "5000"

# Kiểm tra port 8000 (HTTP)
netstat -ano | findstr "8000"
```

Nếu cả hai port đều show, servers chạy bình thường!
