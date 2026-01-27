class Cart {
    constructor() {
        // 1. Tải từ LocalStorage nếu có
        this.items = JSON.parse(localStorage.getItem('my_restaurant_cart')) || [];
        // Cập nhật UI ngay khi khởi tạo để hiển thị số lượng cũ (nếu có)
        // Lưu ý: Cần đảm bảo DOM đã load xong mới gọi updateUI, hoặc gọi thủ công sau khi new Cart()
    }

    save() {
        // Hàm phụ trợ để lưu data
        localStorage.setItem('my_restaurant_cart', JSON.stringify(this.items));
        this.updateUI();
    }

    add(product) {
        const existingItem = this.items.find(item => item.product.id === product.id);
        if (existingItem) {
            existingItem.quantity++;
        } else {
            this.items.push({ product: product, quantity: 1 });
        }
        this.save(); // Lưu và update UI
    }

    remove(productId) {
        this.items = this.items.filter(item => item.product.id !== productId);
        this.save();
    }
    
    // Thêm hàm giảm số lượng (Optional)
    decrease(productId) {
        const item = this.items.find(item => item.product.id === productId);
        if (item) {
            item.quantity--;
            if (item.quantity <= 0) {
                this.remove(productId);
            } else {
                this.save();
            }
        }
    }

    clearCart() {
        this.items = [];
        this.save();
    }

    getTotal() {
        return this.items.reduce((total, item) => total + (item.product.price * item.quantity), 0);
    }

    updateUI() {
        const cartContainer = document.getElementById('cart-items');
        const countBadge = document.getElementById('cart-count');
        const totalEl = document.getElementById('total-price');
        const subTotalEl = document.getElementById('sub-total');

        // Kiểm tra xem các element có tồn tại không để tránh lỗi
        if (!cartContainer || !countBadge || !totalEl) return;

        countBadge.innerText = this.items.reduce((sum, item) => sum + item.quantity, 0);

        if (this.items.length === 0) {
            cartContainer.innerHTML = '<div class="flex flex-col items-center justify-center py-8 text-gray-400"><i class="fa-solid fa-basket-shopping text-3xl mb-2"></i><p class="text-sm">Giỏ hàng trống</p></div>';
        } else {
            cartContainer.innerHTML = this.items.map(item => {
                const price = new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(item.product.price * item.quantity);
                return `
                <div class="flex gap-3 items-center bg-gray-50 p-2 rounded-lg border border-gray-100 mb-2">
                    <img src="${item.product.image}" class="w-12 h-12 rounded-md object-cover" onerror="this.src='https://placehold.co/100'">
                    <div class="flex-1 min-w-0">
                        <h4 class="text-sm font-bold text-gray-800 truncate">${item.product.name}</h4>
                        <p class="text-xs text-blue-600 font-semibold">${price}</p>
                    </div>
                    <div class="flex items-center gap-2">
                        <span class="text-xs font-bold bg-white px-2 py-1 rounded border shadow-sm">x${item.quantity}</span>
                        <button onclick="cart.remove(${item.product.id})" class="text-gray-400 hover:text-red-500 w-6 h-6 flex items-center justify-center"><i class="fa-solid fa-xmark"></i></button>
                    </div>
                </div>
                `;
            }).join('');
        }

        const fmtTotal = new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(this.getTotal());
        totalEl.innerText = fmtTotal;
        if(subTotalEl) subTotalEl.innerText = fmtTotal;
    }

    async submitOrder() {
        if (this.items.length === 0) {
            alert("Giỏ hàng đang trống!");
            return;
        }

        // Cố gắng lấy user/table từ localStorage hoặc giữ hardcode
        const currentUser = 1; // Nên lấy dynamic
        const currentTable = 4; // Nên lấy dynamic

        const orderData = {
            user_id: currentUser, 
            table_id: currentTable,
            total: this.getTotal(),
            items: this.items.map(item => ({
                id: item.product.id,
                quantity: item.quantity,
                price: item.product.price
            }))
        };

        const btn = document.getElementById('btn-checkout');
        const originalText = btn ? btn.innerText : 'Thanh toán';
        if(btn) {
            btn.innerText = "Đang xử lý...";
            btn.disabled = true;
        }

        try {
            const response = await fetch('api/place_order.php', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json' // <--- QUAN TRỌNG: Fix lỗi thiếu header
                },
                body: JSON.stringify(orderData)
            });
            
            // Kiểm tra nếu server trả về HTML lỗi thay vì JSON
            const contentType = response.headers.get("content-type");
            if (!contentType || !contentType.includes("application/json")) {
                throw new Error("Server không trả về JSON!");
            }

            const result = await response.json();

            if (response.ok) {
                alert("🎉 " + result.message);
                this.clearCart();
            } else {
                alert("❌ Lỗi: " + (result.message || "Có lỗi xảy ra"));
            }
        } catch (error) {
            console.error(error);
            alert("❌ Lỗi kết nối server hoặc lỗi dữ liệu!");
        } finally {
            if(btn) {
                btn.innerText = originalText;
                btn.disabled = false;
            }
        }
    }
}

// KHỞI TẠO GLOBAL
// const cart = new Cart(); 
// document.addEventListener('DOMContentLoaded', () => cart.updateUI());