<?php
header('Content-Type: text/html; charset=utf-8');
header('X-UA-Compatible: IE=edge');
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="Content-Type" content="text/html; charset=utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Restaurant POS System</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;500;600;700&family=Noto+Sans+JP:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="css/style.css">
</head>
<body class="bg-gray-50 h-screen flex flex-col overflow-hidden">

    <header class="bg-white border-b border-gray-200 h-16 flex-none z-20">
        <div class="h-full px-6 flex justify-between items-center">
            <div class="flex items-center gap-3">
                <div class="w-10 h-10 bg-blue-600 rounded-xl flex items-center justify-center text-white text-xl shadow-lg shadow-blue-200">
                    <i class="fa-solid fa-utensils"></i>
                </div>
                <div>
                    <h1 class="text-lg font-bold text-gray-800 leading-tight">POS System</h1>
                    <p class="text-xs text-gray-500 font-medium">Quản lý đặt món</p>
                </div>
            </div>
            
            <div class="flex items-center gap-4">
                <div class="px-4 py-1.5 bg-blue-50 text-blue-700 rounded-full text-sm font-semibold border border-blue-100">
                    <i class="fa-solid fa-chair mr-1"></i> Bàn số 04
                </div>
                <div class="flex items-center gap-3 pl-4 border-l border-gray-200">
                    <div class="text-right hidden sm:block">
                        <p class="text-sm font-bold text-gray-800">Admin User</p>
                        <p class="text-xs text-gray-500">Quản lý</p>
                    </div>
                    <div class="w-9 h-9 bg-gray-200 rounded-full flex items-center justify-center text-gray-500">
                        <i class="fa-solid fa-user"></i>
                    </div>
                </div>
            </div>
        </div>
    </header>

    <main class="flex-1 flex overflow-hidden">
        
        <section class="flex-1 flex flex-col min-w-0 bg-gray-50">
            <div class="px-6 py-4 flex gap-3 overflow-x-auto no-scrollbar">
                <button data-category="0" class="px-5 py-2 bg-gray-900 text-white rounded-lg text-sm font-medium shadow-md transition transform hover:scale-105">Tất cả</button>
                <button data-category="1" class="px-5 py-2 bg-white text-gray-600 border border-gray-200 rounded-lg text-sm font-medium hover:bg-gray-50 hover:border-gray-300 transition">Khai vị</button>
                <button data-category="2" class="px-5 py-2 bg-white text-gray-600 border border-gray-200 rounded-lg text-sm font-medium hover:bg-gray-50 hover:border-gray-300 transition">Món chính</button>
                <button data-category="5" class="px-5 py-2 bg-white text-gray-600 border border-gray-200 rounded-lg text-sm font-medium hover:bg-gray-50 hover:border-gray-300 transition">Đồ uống</button>
            </div>

            <div class="flex-1 overflow-y-auto p-6 pt-0">
                <div id="menu-grid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6 pb-20">
                    <div class="col-span-full flex flex-col items-center justify-center py-20 text-gray-400">
                        <i class="fa-solid fa-circle-notch fa-spin text-3xl mb-3 text-blue-500"></i>
                        <p>Đang tải thực đơn...</p>
                    </div>
                </div>
            </div>
        </section>

        <aside class="w-96 bg-white border-l border-gray-200 flex flex-col shadow-xl z-10">
            <div class="p-5 border-b border-gray-100 flex justify-between items-center bg-white">
                <h2 class="text-lg font-bold text-gray-800 flex items-center gap-2">
                    Giỏ hàng <span id="cart-count" class="bg-blue-600 text-white text-xs font-bold px-2 py-0.5 rounded-full">0</span>
                </h2>
                <button onclick="cart.clearCart()" class="text-xs font-medium text-red-500 hover:text-red-700 hover:bg-red-50 px-2 py-1 rounded transition">
                    <i class="fa-solid fa-trash-can mr-1"></i> Xóa hết
                </button>
            </div>

            <div id="cart-items" class="flex-1 overflow-y-auto p-5 space-y-3 bg-white">
                </div>

            <div class="p-5 bg-gray-50 border-t border-gray-200 space-y-4">
                <div class="space-y-2 text-sm">
                    <div class="flex justify-between text-gray-500">
                        <span>Tạm tính</span>
                        <span id="sub-total" class="font-medium text-gray-800">0 ₫</span>
                    </div>
                    <div class="flex justify-between text-gray-500">
                        <span>Thuế (0%)</span>
                        <span class="font-medium text-gray-800">0 ₫</span>
                    </div>
                    <div class="flex justify-between text-base font-bold text-gray-900 pt-2 border-t border-gray-200 mt-2">
                        <span>Tổng cộng</span>
                        <span id="total-price" class="text-blue-600 text-xl">0 ₫</span>
                    </div>
                </div>

                <button id="btn-checkout" onclick="cart.submitOrder()" class="w-full bg-gray-900 text-white py-3.5 rounded-xl font-bold shadow-lg shadow-gray-300 hover:bg-black hover:shadow-xl active:scale-95 transition flex justify-center items-center gap-2">
                    <i class="fa-solid fa-paper-plane"></i> Gửi đơn xuống bếp
                </button>
            </div>
        </aside>

    </main>

    <script src="js/Product.js"></script>
    <script src="js/Cart.js"></script>
    <script src="js/app.js"></script>
</body>
</html>
