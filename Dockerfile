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

# Cấu hình PHP.ini để sử dụng UTF-8
RUN echo 'default_charset = "UTF-8"' >> /usr/local/etc/php/conf.d/charset.ini

# Cấu hình Apache để sử dụng UTF-8
RUN echo 'AddDefaultCharset UTF-8' > /etc/apache2/conf-available/charset.conf && \
    a2enconf charset

# Tạo .htaccess để set UTF-8
RUN printf 'AddDefaultCharset UTF-8\nAddType text/html; charset=utf-8 .html\nAddType text/html; charset=utf-8 .php\nAddType text/javascript; charset=utf-8 .js\nAddType text/css; charset=utf-8 .css\n' > /var/www/html/.htaccess