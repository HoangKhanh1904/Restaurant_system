# Sử dụng PHP 8.2 kèm Apache web server
FROM php:8.2-apache

# Cài đặt extension pdo_mysql để PHP kết nối được với MySQL
RUN docker-php-ext-install pdo pdo_mysql

# Bật mod_rewrite của Apache (để hỗ trợ URL đẹp nếu sau này cần)
RUN a2enmod rewrite

# Copy toàn bộ code vào thư mục web của container
COPY . /var/www/html/

# Cấp quyền cho thư mục (để tránh lỗi permission)
RUN chown -R www-data:www-data /var/www/html
