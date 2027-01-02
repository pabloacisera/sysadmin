# Nginx

**Nginx** (se pronuncia "engine-x") es un servidor web y proxy inverso de código abierto. Puede servir archivos estáticos (HTML, imágenes), recibir tráfico HTTP/HTTPS de clientes y reenviarlo a una aplicación interna (proxy inverso), y repartir carga entre varios servidores.

## ¿Para qué sirve?

1. **Servidor web:** entregar páginas y archivos estáticos directamente al navegador.
2. **Proxy inverso:** ponerse delante de una aplicación (por ejemplo, un servicio en `127.0.0.1:8080`) para exponerla por el puerto 80/443, agregar HTTPS o controlar el acceso.
3. **Varios sitios en un mismo equipo:** alojar múltiples dominios o aplicaciones en una sola IP usando *server blocks* (virtual hosts).

## Conceptos clave

- **Puerto 80/443:** HTTP usa el puerto 80 y HTTPS el 443 por defecto.
- **Server block (bloque de servidor):** bloque de configuración que define cómo atender un sitio (dominio, puerto, certificado, rutas). Es el equivalente a un "virtual host".
- **Proxy inverso:** Nginx recibe la petición del cliente y la reenvía a otro servicio interno; el cliente no habla directo con la app.
- **Estructura en Debian/Ubuntu:** la configuración principal está en `/etc/nginx/nginx.conf`; los sitios se definen en `/etc/nginx/sites-available/` y se activan con un enlace simbólico en `/etc/nginx/sites-enabled/`.
- **Validar y recargar:** `nginx -t` comprueba la sintaxis antes de aplicar cambios; `systemctl reload nginx` recarga sin cortar conexiones.

## Cuándo usarlo

- Exponer una app web local de forma ordenada (HTTP/HTTPS).
- Publicar varios servicios en el mismo servidor.
- Como alternativa liviana cuando no necesitás la configuración automática de certificados de Caddy.

**Siguiente lectura:** [Guía: Instalación y configuración básica de Nginx](../docs/guides/guia-nginx.md)