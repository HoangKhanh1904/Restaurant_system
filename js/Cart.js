class Cart {
    constructor() {
        this.items = [];
    }

    add(product) {
        const existingItem = this.items.find(item => item.product.id === product.id);
        if (existingItem) {
            existingItem.quantity++;
        } else {
            this.items.push({ product: product, quantity: 1 });
        }
        this.updateUI();
    }

    remove(productId) {
        this.items = this.items.filter(item => item.product.id !== productId);
        this.updateUI();
    }

    clearCart() {
        this.items = [];
        this.updateUI();
    }

    getTotal() {
        return this.items.reduce((total, item) => total + (item.product.price * item.quantity), 0);
    }

    updateUI() {
        const cartContainer = document.getElementById('cart-items');
        const countBadge = document.getElementById('cart-count');
        const totalEl = document.getElementById('total-price');
        const subTotalEl = document.getElementById('sub-total');

        countBadge.innerText = this.items.reduce((sum, item) => sum + item.quantity, 0);

        if (this.items.length === 0) {
            cartContainer.innerHTML = '<div class="flex flex-col items-center justify-center py-8 text-gray-400"><i class="fa-solid fa-basket-shopping text-3xl mb-2"></i><p class="text-sm">Giỏ hàng trống</p></div>';
        } else {
            cartContainer.innerHTML = this.items.map(item => {
                const price = new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(item.product.price * item.quantity);
                return `
                <div class="flex gap-3 items-center bg-gray-50 p-2 rounded-lg border border-gray-100">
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
        subTotalEl.innerText = fmtTotal;
    }

    async submitOrder() {
        if (this.items.length === 0) {
            alert("Giỏ hàng đang trống!");
            return;
        }

        // Tạm thời hardcode user 1 (Admin) và bàn số 4
        const orderData = {
            user_id: 1, 
            table_id: 4,
            total: this.getTotal(),
            items: this.items.map(item => ({
                id: item.product.id,
                quantity: item.quantity,
                price: item.product.price
            }))
        };

        const btn = document.getElementById('btn-checkout');
        const originalText = btn.innerText;
        btn.innerText = "Đang xử lý...";
        btn.disabled = true;

        try {
            const response = await fetch('api/place_order.php', {
                method: 'POST',
                body: JSON.stringify(orderData)
            });
            const result = await response.json();

            if (response.ok) {
                alert("🎉 " + result.message);
                this.clearCart();
            } else {
                alert("❌ Lỗi: " + result.message);
            }
        } catch (error) {
            console.error(error);
            alert("❌ Lỗi kết nối server!");
        } finally {
            btn.innerText = originalText;
            btn.disabled = false;
        }
    }
}