class Product {
    constructor(id, name, price, image, category) {
        this.id = id;
        this.name = name;
        this.price = Number(price);
        this.image = image;
        this.category = category;
    }

    renderHTML() {
        const formattedPrice = new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(this.price);
        return `
        <div class="bg-white rounded-xl border border-gray-100 shadow-sm hover:shadow-md transition overflow-hidden flex flex-col animate-fade-in group">
            <div class="product-image-wrapper relative">
                <img src="${this.image}" alt="${this.name}" onerror="this.src='https://placehold.co/400x300?text=No+Image'">
                <button onclick="openUploadModal(${this.id}, '${this.name.replace(/'/g, "\\'")}')" class="absolute top-2 right-2 bg-white/90 backdrop-blur px-2.5 py-1.5 text-xs font-medium rounded-md shadow-sm text-gray-700 hover:bg-blue-600 hover:text-white transition opacity-0 group-hover:opacity-100" title="Upload ảnh">
                    <i class="fa-solid fa-image mr-1"></i> Upload
                </button>
            </div>
            <div class="p-4 flex flex-col flex-1">
                <h3 class="font-bold text-gray-800 text-lg mb-1 line-clamp-1">${this.name}</h3>
                <div class="mt-auto flex justify-between items-center">
                    <span class="text-blue-600 font-bold text-lg">${formattedPrice}</span>
                    <button onclick="app.addToCart(${this.id})" class="w-9 h-9 rounded-full bg-gray-100 text-gray-600 group-hover:bg-blue-600 group-hover:text-white flex items-center justify-center transition shadow-sm">
                        <i class="fa-solid fa-plus"></i>
                    </button>
                </div>
            </div>
        </div>
        `;
    }
}