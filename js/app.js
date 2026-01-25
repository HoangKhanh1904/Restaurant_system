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
            const url = 'http://localhost:5000/api/menu/items';
            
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
                // Remove active state from all buttons
                document.querySelectorAll('[data-category]').forEach(b => {
                    b.classList.remove('bg-gray-900', 'text-white', 'shadow-md');
                    b.classList.add('bg-white', 'text-gray-600', 'border', 'border-gray-200');
                });
                
                // Add active state to clicked button
                button.classList.remove('bg-white', 'text-gray-600', 'border', 'border-gray-200');
                button.classList.add('bg-gray-900', 'text-white', 'shadow-md');
                
                // Set category and apply filters
                const categoryId = parseInt(button.getAttribute('data-category'));
                this.currentCategory = categoryId;
                this.applyFiltersAndSort();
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

// ===================== TABLE MAP UI =====================
const TABLE_API_BASE = "http://localhost:5000";
let selectedTable = null; // {table_id, table_number, capacity, status}

function openTableMap() {
  const modal = document.getElementById("tablemap-modal");
  if (!modal) return;

  modal.classList.remove("hidden");
  modal.classList.add("flex");
  loadTables();
}

function closeTableMap() {
  const modal = document.getElementById("tablemap-modal");
  if (!modal) return;

  modal.classList.add("hidden");
  modal.classList.remove("flex");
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
      border rounded-xl p-3 text-left transition
      hover:shadow-md hover:-translate-y-[1px]
      ${tableColor(t.status)}
      ${isSelected ? "ring-2 ring-gray-800" : ""}
    `;

    card.innerHTML = `
      <div class="font-bold">Bàn ${t.table_number}</div>
      <div class="text-xs opacity-80">Sức chứa: ${t.capacity}</div>
      <div class="text-xs mt-1 font-semibold">Trạng thái: ${t.status}</div>
    `;

    card.addEventListener("click", () => {
      selectedTable = t;

      // Update label on header
      const label = document.getElementById("current-table-label");
      if (label) {
        const num = String(t.table_number).padStart(2, "0");
        label.textContent = `Bàn số ${num}`;
      }

      // store for later (SCRUM-56 reserve form)
      window.__selectedTableId = t.table_id;

      // rerender for selected ring
      renderTableMap(tables);

      // close modal after pick
      closeTableMap();
    });

    wrap.appendChild(card);
  });
}

async function loadTables() {
  try {
    const res = await fetch(`${TABLE_API_BASE}/api/tables`);
    const data = await res.json();

    // API của bạn có dạng {success:true, tables:[...]}
    const tables = Array.isArray(data) ? data : (data.tables || []);
    renderTableMap(tables);
  } catch (e) {
    console.error("Load tables failed:", e);
    alert("Không tải được danh sách bàn. Kiểm tra API /api/tables");
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const openBtn = document.getElementById("btn-open-tablemap");
  const closeBtn = document.getElementById("btn-close-tablemap");
  const refreshBtn = document.getElementById("btn-refresh-tables");
  const modal = document.getElementById("tablemap-modal");

  if (openBtn) openBtn.addEventListener("click", openTableMap);
  if (closeBtn) closeBtn.addEventListener("click", closeTableMap);
  if (refreshBtn) refreshBtn.addEventListener("click", loadTables);

  // click outside to close
  if (modal) {
    modal.addEventListener("click", (e) => {
      if (e.target === modal) closeTableMap();
    });
  }
});

// ===================== SCRUM-56: RESERVE FORM UI =====================
function openReserveModal() {
  const modal = document.getElementById("reserve-modal");
  if (!modal) return;

  const tableId = window.__selectedTableId;
  const label = document.getElementById("reserve-table-label");

  if (!tableId) {
    alert("Bạn chưa chọn bàn. Hãy bấm 'Chọn bàn' trước.");
    return;
  }

  if (label) label.textContent = `Table ID: ${tableId}`;
  modal.classList.remove("hidden");
  modal.classList.add("flex");
}

function closeReserveModal() {
  const modal = document.getElementById("reserve-modal");
  if (!modal) return;
  modal.classList.add("hidden");
  modal.classList.remove("flex");
}

// convert datetime-local -> "YYYY-MM-DD HH:MM:SS"
function toMysqlDatetime(dtLocal) {
  // dtLocal: "2026-01-26T19:00"
  if (!dtLocal) return "";
  const [date, time] = dtLocal.split("T");
  return `${date} ${time}:00`;
}

async function submitReservation(e) {
  e.preventDefault();

  const tableId = window.__selectedTableId;
  if (!tableId) {
    alert("Bạn chưa chọn bàn.");
    return;
  }

  const userId = Number(document.getElementById("reserve-user-id").value);
  const guestCount = Number(document.getElementById("reserve-guest-count").value);
  const dtLocal = document.getElementById("reserve-time").value;
  const note = (document.getElementById("reserve-note").value || "").trim();

  if (!userId || userId < 1) {
    alert("Vui lòng nhập User ID hợp lệ.");
    return;
  }
  if (!guestCount || guestCount < 1) {
    alert("Vui lòng nhập số khách hợp lệ.");
    return;
  }
  if (!dtLocal) {
    alert("Vui lòng chọn thời gian đặt bàn.");
    return;
  }

  const payload = {
    user_id: userId,
    table_id: Number(tableId),
    guest_count: guestCount,
    reservation_time: toMysqlDatetime(dtLocal),
    note: note
  };

  try {
    const res = await fetch(`${TABLE_API_BASE}/api/reservations`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await res.json();

    if (!res.ok) {
      alert(`Đặt bàn thất bại: ${data.error || data.message || "UNKNOWN"}`);
      return;
    }

    alert(`Đặt bàn thành công! Reservation ID: ${data.reservation_id}`);
    closeReserveModal();

    // refresh table map (nếu bạn muốn nhìn thấy bàn chuyển Reserved)
    // loadTables() là hàm SCRUM-55
    if (typeof loadTables === "function") {
      // mở table map lại để xem trạng thái (tuỳ bạn)
      await loadTables();
    }
  } catch (err) {
    console.error(err);
    alert("Lỗi khi gọi API đặt bàn.");
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const openBtn = document.getElementById("btn-open-reserve");
  const closeBtn = document.getElementById("btn-close-reserve");
  const cancelBtn = document.getElementById("btn-cancel-reserve");
  const form = document.getElementById("reserve-form");
  const modal = document.getElementById("reserve-modal");

  if (openBtn) openBtn.addEventListener("click", openReserveModal);
  if (closeBtn) closeBtn.addEventListener("click", closeReserveModal);
  if (cancelBtn) cancelBtn.addEventListener("click", closeReserveModal);
  if (form) form.addEventListener("submit", submitReservation);

  if (modal) {
    modal.addEventListener("click", (e) => {
      if (e.target === modal) closeReserveModal();
    });
  }
});