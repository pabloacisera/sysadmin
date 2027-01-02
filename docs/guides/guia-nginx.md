# Guía: Instalación y configuración básica de Nginx

## Metadatos
* **Categoría:** `docs/guides/` · Servicios web / Nginx
* **Relacionados:** [Herramienta: Nginx](../../tools/nginx.md), [Auto-hospedaje de servicios web (Systemd + Nginx/Caddy)](./self-hosting-web-services.md), [Guía: LXC](./guia-lxc.md)

---

## 1. Qué es y para qué sirve

**Nginx** es un servidor web (programa que responde pedidos HTTP/HTTPS) y también un [proxy inverso](../glosario.md) (intermediario que recibe las peticiones y las reenvía a una aplicación interna).

Sirve para:
- Publicar una página o archivos estáticos.
- Poner un único punto de entrada delante de una app que escucha en `127.0.0.1:PUERTO`.
- Alojar varios sitios en el mismo equipo usando *server blocks* (bloques de servidor, también llamados virtual hosts).

> Para el caso completo de proxy inverso con HTTPS y `systemd`, ver [Auto-hospedaje de servicios web](./self-hosting-web-services.md).

## 2. Prerrequisitos

- Debian/Ubuntu con acceso `sudo`.
- Puerto 80 libre (ningún otro servicio escuchando ahí).

```bash
# Ver qué está usando el puerto 80 (si hay algo)
sudo ss -ltnp | grep ':80 '
```

## 3. Instalación

```bash
sudo apt update
sudo apt install -y nginx
```

Verificar que quedó activo:

```bash
systemctl status nginx
curl -I http://localhost
```

Si responde `HTTP/1.1 200 OK` (o similar), Nginx está funcionando.

## 4. Estructura de configuración (Debian/Ubuntu)

| Ruta | Para qué |
|---|---|
| `/etc/nginx/nginx.conf` | Configuración global. |
| `/etc/nginx/sites-available/` | Archivos de sitio disponibles (uno por sitio/app). |
| `/etc/nginx/sites-enabled/` | Enlaces simbólicos a los sitios activos. |
| `/var/www/html/` | Contenido estático por defecto. |
| `/var/log/nginx/access.log` | Registro de accesos. |
| `/var/log/nginx/error.log` | Registro de errores. |

Nginx solo carga los sitios que tienen un enlace en `sites-enabled/`.

## 5. Configuración básica: un sitio estático

Crear un directorio y una página de prueba:

```bash
sudo mkdir -p /var/www/mi-sitio
echo '<h1>Hola desde Nginx</h1>' | sudo tee /var/www/mi-sitio/index.html
```

Crear el archivo de sitio en `sites-available`:

```bash
sudo tee /etc/nginx/sites-available/mi-sitio > /dev/null << 'EOF'
server {
    listen 80;
    server_name _;                 # _ = acepta cualquier nombre/host

    root /var/www/mi-sitio;
    index index.html;

    location / {
        try_files $uri $uri/ =404;
    }
}
EOF
```

Activar el sitio y desactivar el default (opcional, si querés que este responda en el puerto 80):

```bash
sudo ln -sf /etc/nginx/sites-available/mi-sitio /etc/nginx/sites-enabled/mi-sitio
sudo rm -f /etc/nginx/sites-enabled/default
```

Validar la sintaxis y recargar (nunca recargues sin validar):

```bash
sudo nginx -t
sudo systemctl reload nginx
```

Probar:

```bash
curl http://localhost
```

## 6. Operación básica

```bash
sudo nginx -t                  # comprobar sintaxis de la config
sudo systemctl reload nginx    # recargar config sin cortar conexiones
sudo systemctl restart nginx   # reiniciar el servicio
sudo systemctl status nginx    # ver estado
sudo tail -f /var/log/nginx/error.log   # ver errores en vivo
```

> `reload` aplica cambios de configuración; `restart` corta y levanta el proceso. Preferí `reload` tras editar sitios.

## 7. Siguiente paso: proxy inverso y HTTPS

Para exponer una aplicación interna (por ejemplo un servicio en `127.0.0.1:8088`) detrás de Nginx con TLS, ver el caso práctico en [Auto-hospedaje de servicios web](./self-hosting-web-services.md) (sección "Proxy Inverso HTTPS").

## 8. Buenas prácticas

- Un archivo por sitio en `sites-available/`; activar/desactivar con enlaces simbólicos.
- Ejecutar siempre `sudo nginx -t` antes de `reload`.
- No exponer la app directa a internet si puede ir detrás del proxy; hacela escuchar en `127.0.0.1`.
- Revisar `/var/log/nginx/error.log` ante cualquier `502/504` o fallo de arranque.
