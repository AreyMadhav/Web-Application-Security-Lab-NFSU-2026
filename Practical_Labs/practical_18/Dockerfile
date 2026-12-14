FROM php:8.2-apache
COPY app/ /var/www/html/
RUN printf '<FilesMatch "\\.phtml$">\nSetHandler application/x-httpd-php\n</FilesMatch>\n' > /etc/apache2/conf-available/phtml-handler.conf \
 && a2enconf phtml-handler \
 && chown -R www-data:www-data /var/www/html/uploads \
 && chmod 755 /var/www/html/uploads
