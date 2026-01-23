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