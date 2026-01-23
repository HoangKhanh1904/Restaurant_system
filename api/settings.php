<?php
/**
 * Settings Management API
 * Handles all system settings, user profiles, restaurant info, etc.
 */

header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
header('Access-Control-Allow-Methods: GET, POST, PUT, DELETE');
header('Access-Control-Allow-Headers: Content-Type, Authorization');

require_once 'config.php';
require_once 'database.py'; // Use PHP-Python bridge if needed

// Error handler
function sendResponse($success, $message, $data = null) {
    http_response_code($success ? 200 : 400);
    echo json_encode([
        'success' => $success,
        'message' => $message,
        'data' => $data
    ], JSON_UNESCAPED_UNICODE);
    exit;
}

// Get request method and action
$method = $_SERVER['REQUEST_METHOD'];
$action = $_GET['action'] ?? '';

// Authentication check
function checkAuth() {
    $token = $_SERVER['HTTP_AUTHORIZATION'] ?? '';
    if (!$token || !preg_match('/Bearer\s(.+)/', $token, $matches)) {
        sendResponse(false, 'Token không hợp lệ', null);
    }
    // Verify token logic here
    return true;
}

// ===== USER PROFILE ENDPOINTS =====

if ($action === 'profile') {
    checkAuth();
    
    if ($method === 'GET') {
        // Get user profile
        $userId = $_GET['id'] ?? '';
        // Get from database
        sendResponse(true, 'Lấy hồ sơ thành công', [
            'id' => 1,
            'username' => 'admin',
            'fullname' => 'Admin User',
            'email' => 'admin@restaurant.com',
            'phone' => '0123456789',
            'position' => 'Quản lý nhà hàng',
            'role' => 'manager',
            'avatar' => 'avatar.jpg'
        ]);
    } elseif ($method === 'PUT') {
        // Update user profile
        $data = json_decode(file_get_contents('php://input'), true);
        // Update in database
        sendResponse(true, 'Cập nhật hồ sơ thành công', $data);
    }
}

// ===== RESTAURANT SETTINGS ENDPOINTS =====

if ($action === 'restaurant') {
    checkAuth();
    
    if ($method === 'GET') {
        // Get restaurant info
        sendResponse(true, 'Lấy thông tin nhà hàng thành công', [
            'name' => 'Nhà Hàng Phở Nổi Tiếng',
            'phone' => '0123456789',
            'address' => '123 Đường ABC, Quận 1',
            'email' => 'contact@restaurant.com',
            'openingTime' => '06:00',
            'closingTime' => '23:00',
            'vatRate' => 10,
            'serviceFee' => 5,
            'description' => 'Nhà hàng ẩm thực Việt',
            'logo' => 'logo.png'
        ]);
    } elseif ($method === 'PUT') {
        // Update restaurant info
        $data = json_decode(file_get_contents('php://input'), true);
        // Update in database
        sendResponse(true, 'Cập nhật thông tin nhà hàng thành công', $data);
    }
}

// ===== TABLE MANAGEMENT ENDPOINTS =====

if ($action === 'tables') {
    checkAuth();
    
    if ($method === 'GET') {
        // Get all tables
        sendResponse(true, 'Lấy danh sách bàn thành công', [
            ['id' => 1, 'name' => 'Bàn 1', 'status' => 'available', 'capacity' => 6],
            ['id' => 2, 'name' => 'Bàn 2', 'status' => 'occupied', 'capacity' => 6],
            ['id' => 3, 'name' => 'Bàn 3', 'status' => 'reserved', 'capacity' => 4]
        ]);
    } elseif ($method === 'POST') {
        // Create new table
        $data = json_decode(file_get_contents('php://input'), true);
        // Insert to database
        sendResponse(true, 'Tạo bàn thành công', $data);
    } elseif ($method === 'PUT') {
        // Update table
        $data = json_decode(file_get_contents('php://input'), true);
        sendResponse(true, 'Cập nhật bàn thành công', $data);
    } elseif ($method === 'DELETE') {
        // Delete table
        $tableId = $_GET['id'] ?? '';
        sendResponse(true, 'Xóa bàn thành công', null);
    }
}

// ===== TABLE CONFIGURATION ENDPOINTS =====

if ($action === 'table-config') {
    checkAuth();
    
    if ($method === 'GET') {
        // Get table configuration
        sendResponse(true, 'Lấy cấu hình bàn thành công', [
            'capacity' => 6,
            'prefix' => 'Bàn',
            'defaultStatus' => 'available'
        ]);
    } elseif ($method === 'PUT') {
        // Update table configuration
        $data = json_decode(file_get_contents('php://input'), true);
        sendResponse(true, 'Cập nhật cấu hình bàn thành công', $data);
    }
}

// ===== STAFF MANAGEMENT ENDPOINTS =====

if ($action === 'staff') {
    checkAuth();
    
    if ($method === 'GET') {
        // Get all staff
        sendResponse(true, 'Lấy danh sách nhân viên thành công', [
            [
                'id' => 1,
                'name' => 'Nguyễn Văn A',
                'username' => 'staff1',
                'email' => 'staff1@restaurant.com',
                'role' => 'service_staff',
                'status' => 'active',
                'createdAt' => '2025-01-01'
            ],
            [
                'id' => 2,
                'name' => 'Nguyễn Thị B',
                'username' => 'staff2',
                'email' => 'staff2@restaurant.com',
                'role' => 'kitchen_staff',
                'status' => 'active',
                'createdAt' => '2025-01-02'
            ]
        ]);
    } elseif ($method === 'POST') {
        // Add new staff
        $data = json_decode(file_get_contents('php://input'), true);
        // Hash password and insert to database
        $data['password'] = password_hash($data['password'], PASSWORD_BCRYPT);
        sendResponse(true, 'Thêm nhân viên thành công', $data);
    } elseif ($method === 'PUT') {
        // Update staff info
        $data = json_decode(file_get_contents('php://input'), true);
        sendResponse(true, 'Cập nhật thông tin nhân viên thành công', $data);
    } elseif ($method === 'DELETE') {
        // Delete staff
        $staffId = $_GET['id'] ?? '';
        sendResponse(true, 'Xóa nhân viên thành công', null);
    }
}

// ===== SECURITY ENDPOINTS =====

if ($action === 'change-password') {
    checkAuth();
    
    if ($method === 'POST') {
        $data = json_decode(file_get_contents('php://input'), true);
        $currentPassword = $data['currentPassword'] ?? '';
        $newPassword = $data['newPassword'] ?? '';
        
        if (strlen($newPassword) < 8) {
            sendResponse(false, 'Mật khẩu mới phải có ít nhất 8 ký tự', null);
        }
        
        // Verify current password and update new password in database
        sendResponse(true, 'Mật khẩu đã được thay đổi thành công', null);
    }
}

// ===== BACKUP ENDPOINTS =====

if ($action === 'backup') {
    checkAuth();
    
    if ($method === 'POST') {
        // Create backup
        sendResponse(true, 'Tạo sao lưu thành công', [
            'backupId' => uniqid('backup_'),
            'timestamp' => date('Y-m-d H:i:s'),
            'size' => '2.4 GB'
        ]);
    } elseif ($method === 'GET') {
        // Get backup list
        sendResponse(true, 'Lấy danh sách sao lưu thành công', [
            ['id' => 1, 'timestamp' => '2026-01-22 03:45:00', 'size' => '2.4 GB'],
            ['id' => 2, 'timestamp' => '2026-01-21 03:45:00', 'size' => '2.3 GB']
        ]);
    } elseif ($method === 'DELETE') {
        // Delete backup
        sendResponse(true, 'Xóa sao lưu thành công', null);
    }
}

// Default response
sendResponse(false, 'Action không tìm thấy', null);
