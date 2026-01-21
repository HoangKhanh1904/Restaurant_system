class App {
    constructor() {
        this.products = [];
        this.cart = new Cart();
        this.init();
    }

    async init() {
        try {
            const response = await fetch('api/get_menu.php');
            const result = await response.json();
            
            if(result.data) {
                this.products = result.data.map(p => new Product(p.id, p.name, p.price, p.image, p.category));
                this.renderMenu();
            }
        } catch (error) {
            console.error("Lỗi tải menu:", error);
            document.getElementById('menu-grid').innerHTML = '<div class="col-span-3 text-center py-10"><p class="text-red-500 font-medium">Không thể kết nối đến máy chủ!</p></div>';
        }
    }

    renderMenu() {
        const grid = document.getElementById('menu-grid');
        grid.innerHTML = this.products.map(product => product.renderHTML()).join('');
    }

    addToCart(productId) {
        const product = this.products.find(p => p.id === productId);
        if (product) {
            this.cart.add(product);
        }
    }
}

const app = new App();
const cart = app.cart;