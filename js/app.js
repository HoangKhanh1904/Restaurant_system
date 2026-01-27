class App {
    constructor() {
        this.products = [];
        this.filteredProducts = [];
        this.cart = new Cart();
        this.currentCategory = 0;
        this.currentSort = 'default';
        this.searchTerm = '';
        this.categories = [
            { id: 0, name: 'Tất cả' },
            { id: 1, name: 'Khai Vị' },
            { id: 2, name: 'Món Chính' },
            { id: 3, name: 'Mì & Cơm' },
            { id: 4, name: 'Súp' },
            { id: 5, name: 'Đồ Uống' },
            { id: 6, name: 'Tráng Miệng' },
            { id: 7, name: 'Salad' },
            { id: 8, name: 'Thực Phẩm Nhanh' }
        ];
        this.init();
    }

    async init() {
        try {
            await this.loadMenu();
            this.setupCategoryButtons();
            this.setupSearchInput();
            this.setupSortSelect();
        } catch (error) {
            console.error("Lỗi tải menu:", error);
            document.getElementById('menu-grid').innerHTML = '<div class="col-span-full text-center py-10"><p class="text-red-500 font-medium">Không thể kết nối đến máy chủ!</p></div>';
        }
    }

    setupSearchInput() {
        const searchInput = document.getElementById('search-input');
        if (searchInput) {
            searchInput.addEventListener('input', (e) => {
                this.searchTerm = e.target.value.toLowerCase();
                this.applyFiltersAndSort();
            });
        }
    }

    setupSortSelect() {
        const sortSelect = document.getElementById('sort-select');
        if (sortSelect) {
            sortSelect.addEventListener('change', (e) => {
                this.currentSort = e.target.value;
                this.applyFiltersAndSort();
            });
        }
    }

    async loadMenu(categoryId = 0) {
        try {
            // Luôn lấy tất cả mục từ API
            const url = `http://localhost:5000/api/menu/items?category=${categoryId}`;
            
            console.log("Gọi API:", url);
            const response = await fetch(url);
            const result = await response.json();
            
            if(result.items && result.items.length > 0) {
                this.products = result.items.map(p => new Product(
                    p.menu_item_id, 
                    p.name, 
                    parseFloat(p.price), 
                    p.image_url, 
                    p.category_id
                ));
                this.currentCategory = 0;
                this.filteredProducts = this.products;
                this.renderMenu();
            } else {
                document.getElementById('menu-grid').innerHTML = '<div class="col-span-full text-center py-10"><p class="text-gray-500">Không có món ăn nào</p></div>';
            }
        } catch (error) {
            console.error("Lỗi tải menu:", error);
            document.getElementById('menu-grid').innerHTML = '<div class="col-span-full text-center py-10"><p class="text-red-500 font-medium">Không thể kết nối đến máy chủ! ' + error.message + '</p></div>';
        }
    }

    applyFiltersAndSort() {
        let filtered = this.products;
        
        // Lọc theo category nếu không phải "Tất cả" (0)
        if (this.currentCategory > 0) {
            filtered = filtered.filter(p => {
                return p.category === this.currentCategory;
            });
        }
        
        // Lọc theo search
        if (this.searchTerm) {
            filtered = filtered.filter(p => 
                p.name.toLowerCase().includes(this.searchTerm.toLowerCase())
            );
        }

        // Sắp xếp
        filtered = this.sortItems(filtered);
        
        this.filteredProducts = filtered;
        this.renderMenu();
    }

    sortItems(items) {
        const sorted = [...items];
        
        switch(this.currentSort) {
            case 'price-asc':
                sorted.sort((a, b) => a.price - b.price);
                break;
            case 'price-desc':
                sorted.sort((a, b) => b.price - a.price);
                break;
            case 'name-asc':
                sorted.sort((a, b) => a.name.localeCompare(b.name));
                break;
            default:
                break;
        }
        
        return sorted;
    }

    setupCategoryButtons() {
        // Get all category buttons and set up click handlers
        const buttons = document.querySelectorAll('[data-category]');
        buttons.forEach(button => {
            button.addEventListener('click', (e) => {
                // 1. Xóa trạng thái active cũ (giữ nguyên)
                document.querySelectorAll('[data-category]').forEach(b => {
                    b.classList.remove('bg-gray-900', 'text-white', 'shadow-md');
                    b.classList.add('bg-white', 'text-gray-600', 'border', 'border-gray-200');
                });
                
                // 2. Thêm trạng thái active cho nút vừa bấm (giữ nguyên)
                button.classList.remove('bg-white', 'text-gray-600', 'border', 'border-gray-200');
                button.classList.add('bg-gray-900', 'text-white', 'shadow-md');
                
                // 3. Lấy ID danh mục
                const categoryId = parseInt(button.getAttribute('data-category'));
                this.currentCategory = categoryId;
                
                // --- SỬA QUAN TRỌNG TẠI ĐÂY ---
                // Thay vì lọc nội bộ, ta gọi hàm loadMenu để tải dữ liệu mới từ Server
                this.loadMenu(categoryId); 
            });
        });
    }

    renderMenu() {
        const grid = document.getElementById('menu-grid');
        if (this.filteredProducts.length === 0) {
            grid.innerHTML = '<div class="col-span-full text-center py-10"><p class="text-gray-500">Không có món ăn nào</p></div>';
        } else {
            grid.innerHTML = this.filteredProducts.map(product => product.renderHTML()).join('');
        }
    }

    addToCart(productId) {
        const product = this.filteredProducts.find(p => p.id === productId) || 
                       this.products.find(p => p.id === productId);
        if (product) {
            this.cart.add(product);
        }
    }
}

const app = new App();
const cart = app.cart;

// QUAN TRỌNG: Đưa hàm addToCart ra phạm vi toàn cục để HTML gọi được onclick="addToCart(...)"
window.addToCart = (id) => app.addToCart(id);


// ===================== TABLE MAP UI (SƠ ĐỒ BÀN) =====================
const TABLE_API_BASE = "http://localhost:5000";
let selectedTable = null; 

function openTableMap() {
    const modal = document.getElementById("tablemap-modal");
    if (modal) {
        modal.classList.remove("hidden");
        modal.classList.add("flex");
        loadTables();
    }
}

function closeTableMap() {
    const modal = document.getElementById("tablemap-modal");
    if (modal) {
        modal.classList.add("hidden");
        modal.classList.remove("flex");
    }
}

function tableColor(status) {
    if (status === "Available") return "bg-green-50 border-green-300 text-green-800";
    if (status === "Reserved") return "bg-yellow-50 border-yellow-300 text-yellow-800";
    return "bg-red-50 border-red-300 text-red-800";
}

function renderTableMap(tables) {
    const wrap = document.getElementById("table-map");
    if (!wrap) return;

    wrap.innerHTML = "";

    tables.forEach((t) => {
        const isSelected = selectedTable && selectedTable.table_id === t.table_id;

        const card = document.createElement("button");
        card.type = "button";
        card.className = `
            border rounded-xl p-3 text-left transition w-full
            hover:shadow-md hover:-translate-y-[1px]
            ${tableColor(t.status)}
            ${isSelected ? "ring-2 ring-gray-800 scale-95" : ""}
        `;

        card.innerHTML = `
            <div class="font-bold">Bàn ${t.table_number}</div>
            <div class="text-xs opacity-80">Sức chứa: ${t.capacity}</div>
            <div class="text-xs mt-1 font-semibold">Trạng thái: ${t.status}</div>
        `;

        card.addEventListener("click", () => {
            selectedTable = t;

            // 1. Cập nhật nhãn trên Header HTML
            const label = document.getElementById("current-table-label");
            if (label) {
                const num = String(t.table_number).padStart(2, "0");
                label.textContent = `Bàn số ${num}`;
            }

            // 2. LƯU VÀO SESSION STORAGE (Để Cart.js đọc được khi thanh toán)
            sessionStorage.setItem('current_table_id', t.table_id);
            
            // 3. Lưu biến tạm để dùng cho form đặt bàn (Reservation)
            window.__selectedTableId = t.table_id;

            // Render lại để thấy hiệu ứng chọn
            renderTableMap(tables);

            // Đóng modal sau khi chọn
            setTimeout(closeTableMap, 200);
        });

        wrap.appendChild(card);
    });
}

async function loadTables() {
    try {
        const res = await fetch(`${TABLE_API_BASE}/api/tables`);
        const data = await res.json();
        
        // Xử lý linh hoạt format trả về của API
        const tables = Array.isArray(data) ? data : (data.tables || []);
        renderTableMap(tables);
    } catch (e) {
        console.error("Load tables failed:", e);
        const grid = document.getElementById("table-map");
        if(grid) grid.innerHTML = `<p class="text-red-500 col-span-full text-center">Lỗi kết nối API bàn!</p>`;
    }
}


// ===================== RESERVE FORM UI (ĐẶT BÀN) =====================
// Chuyển đổi datetime-local -> MySQL format "YYYY-MM-DD HH:MM:SS"
function toMysqlDatetime(dtLocal) {
    if (!dtLocal) return "";
    const [date, time] = dtLocal.split("T");
    return `${date} ${time}:00`;
}

function openReserveModal() {
    // Ưu tiên lấy từ window variable hoặc session storage
    const tableId = window.__selectedTableId || sessionStorage.getItem('current_table_id');
    
    if (!tableId) {
        alert("Bạn chưa chọn bàn. Hãy bấm nút 'Chọn bàn' ở góc trên trước.");
        // Mở modal chọn bàn cho người dùng tiện
        openTableMap();
        return;
    }

    const modal = document.getElementById("reserve-modal");
    const label = document.getElementById("reserve-table-label");

    if (label) label.textContent = `Bàn ID: ${tableId}`;
    if (modal) {
        modal.classList.remove("hidden");
        modal.classList.add("flex");
    }
}

function closeReserveModal() {
    const modal = document.getElementById("reserve-modal");
    if (modal) {
        modal.classList.add("hidden");
        modal.classList.remove("flex");
    }
}

async function submitReservation(e) {
    e.preventDefault();

    const tableId = window.__selectedTableId || sessionStorage.getItem('current_table_id');
    if (!tableId) {
        alert("Lỗi: Mất thông tin bàn. Vui lòng chọn lại.");
        return;
    }

    const userId = document.getElementById("reserve-user-id").value;
    const guestCount = document.getElementById("reserve-guest-count").value;
    const dtLocal = document.getElementById("reserve-time").value;
    const note = document.getElementById("reserve-note").value || "";

    if (!userId || !guestCount || !dtLocal) {
        alert("Vui lòng điền đầy đủ thông tin bắt buộc.");
        return;
    }

    const payload = {
        user_id: parseInt(userId),
        table_id: parseInt(tableId),
        guest_count: parseInt(guestCount),
        reservation_time: toMysqlDatetime(dtLocal),
        note: note.trim()
    };

    const btn = document.getElementById("btn-submit-reserve");
    const originalText = btn.innerHTML;
    btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Đang gửi...';
    btn.disabled = true;

    try {
        const res = await fetch(`${TABLE_API_BASE}/api/reservations`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const data = await res.json();

        if (!res.ok) {
            throw new Error(data.error || data.message || "Lỗi không xác định");
        }

        alert(`✅ Đặt bàn thành công! Mã: ${data.reservation_id}`);
        closeReserveModal();
        
        // Reset form
        document.getElementById("reserve-form").reset();

        // Tải lại sơ đồ bàn để cập nhật trạng thái
        loadTables();
        
    } catch (err) {
        console.error(err);
        alert(`❌ Đặt bàn thất bại: ${err.message}`);
    } finally {
        btn.innerHTML = originalText;
        btn.disabled = false;
    }
}

// ===================== EVENT LISTENERS (Gộp chung 1 chỗ) =====================
document.addEventListener("DOMContentLoaded", () => {
    // 1. Table Map Events
    const openTableBtn = document.getElementById("btn-open-tablemap");
    const closeTableBtn = document.getElementById("btn-close-tablemap");
    const refreshTableBtn = document.getElementById("btn-refresh-tables");
    const tableModal = document.getElementById("tablemap-modal");

    if (openTableBtn) openTableBtn.addEventListener("click", openTableMap);
    if (closeTableBtn) closeTableBtn.addEventListener("click", closeTableMap);
    if (refreshTableBtn) refreshTableBtn.addEventListener("click", loadTables);
    if (tableModal) {
        tableModal.addEventListener("click", (e) => {
            if (e.target === tableModal) closeTableMap();
        });
    }

    // 2. Reservation Events
    const openResBtn = document.getElementById("btn-open-reserve");
    const closeResBtn = document.getElementById("btn-close-reserve");
    const cancelResBtn = document.getElementById("btn-cancel-reserve");
    const resForm = document.getElementById("reserve-form");
    const resModal = document.getElementById("reserve-modal");

    if (openResBtn) openResBtn.addEventListener("click", openReserveModal);
    if (closeResBtn) closeResBtn.addEventListener("click", closeReserveModal);
    if (cancelResBtn) cancelResBtn.addEventListener("click", closeReserveModal);
    if (resForm) resForm.addEventListener("submit", submitReservation);
    if (resModal) {
        resModal.addEventListener("click", (e) => {
            if (e.target === resModal) closeReserveModal();
        });
    }
    
    // 3. Khôi phục bàn đã chọn từ Session (nếu F5 trang)
    const savedTableId = sessionStorage.getItem('current_table_id');
    if (savedTableId) {
        const label = document.getElementById("current-table-label");
        if(label) label.textContent = `Bàn số ${String(savedTableId).padStart(2, '0')}`;
    }
});