# Auto-hospedaje de servicios web en Debian (Systemd + Nginx/Caddy)

## Metadatos
* **Categoría:** `docs/guides/` · Servicios web / Auto-hospedaje
* **Relacionados:** [Herramienta: Nginx](../../tools/nginx.md), [Guía: Instalación y configuración básica de Nginx](./guia-nginx.md)

---

## Caso práctico: VSCodium Web con HTTPS y Systemd

### 1. Instalación y vinculación del binario
Descomprimimos el paquete en `/opt` y creamos un enlace simbólico en `/usr/local/bin`:

```bash
sudo mkdir -p /opt/vscodium-web
sudo tar -xzvf vscodium-reh-web-linux-x64-*.tar.gz -C /opt/vscodium-web --strip-components=1

sudo ln -s /opt/vscodium-web/bin/codium-server /usr/local/bin/codium-server
```

### 2. Servicio en segundo plano (`systemd`)
> **Nota de arquitectura:** `codium-server` solo habla HTTP plano (no soporta certificados SSL directamente). Por seguridad, lo levantamos escuchando únicamente en `127.0.0.1` (local) para que nadie acceda sin pasar antes por el proxy inverso HTTPS.

```bash
sudo tee /etc/systemd/system/vscodium-web.service > /dev/null << 'EOF'
[Unit]
Description=VSCodium Web Host Server
After=network.target

[Service]
Type=simple
User=pablo-srv
WorkingDirectory=/home/pablo-srv
ExecStart=/opt/vscodium-web/bin/codium-server --host 127.0.0.1 --port 8088 --without-connection-token
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF

# Recargar systemd, habilitar arranque automático e iniciar el servicio
sudo systemctl daemon-reload
sudo systemctl enable --now vscodium-web.service
sudo systemctl status vscodium-web.service
```

### 3. Configuración de dominio local (`/etc/hosts`)
Para poder alojar múltiples aplicaciones internas en el futuro sin mezclar puertos ni certificados, asignamos un nombre de dominio local a nuestra máquina:

```bash
echo "127.0.0.1 codium.local" | sudo tee -a /etc/hosts
```

### 4. Proxy Inverso HTTPS (Elegir Opción A o Opción B)
Los navegadores modernos bloquean los *Service Workers* (necesarios para la vista previa de Markdown en VSCodium Web) si no hay HTTPS real. Para resolverlo, colocamos un proxy inverso delante de `codium-server`.

#### Opción A: Usando Nginx (Estándar de industria / Certificados manuales)

##### A.1. Instalación de Nginx
```bash
sudo apt update && sudo apt install -y nginx
```

##### A.2. Generación de certificado autofirmado (OpenSSL)
Creamos una carpeta dedicada por aplicación dentro de `/etc/nginx/ssl/` para que futuros certificados no se mezclen:

* **`openssl req`**: Herramienta para generar solicitudes o certificados directamente.
* **`-x509`**: Crea un certificado autofirmado listo para usar (sin entidad externa).
* **`-newkey rsa:2048`**: Genera una clave privada nueva RSA de 2048 bits.
* **`-nodes`**: (*No DES*) Guarda la clave privada sin contraseña para que el servidor reinicie sin intervención manual.
* **`-keyout` / `-out`**: Rutas de la clave privada (`key.pem`) y del certificado público (`cert.pem`).
* **`-days 365`**: Validez del certificado (1 año).
* **`-subj "/CN=codium.local"`**: Define el dominio del certificado sin preguntas interactivas.

```bash
sudo mkdir -p /etc/nginx/ssl/vscodium

sudo openssl req -x509 -newkey rsa:2048 -nodes \
  -keyout /etc/nginx/ssl/vscodium/key.pem \
  -out /etc/nginx/ssl/vscodium/cert.pem \
  -days 365 -subj "/CN=codium.local"

# Asegurar permisos estrictos sobre la clave privada
sudo chmod 600 /etc/nginx/ssl/vscodium/key.pem
```

##### A.3. Configuración del sitio en Nginx (Multisitio y WebSockets)
Cada aplicación futura tendrá su propio archivo en `/etc/nginx/sites-available/`. Nginx usa SNI para entregar el certificado correcto según el dominio solicitado:

```bash
sudo tee /etc/nginx/sites-available/vscodium > /dev/null << 'EOF'
server {
    listen 443 ssl;
    server_name codium.local;

    ssl_certificate /etc/nginx/ssl/vscodium/cert.pem;
    ssl_certificate_key /etc/nginx/ssl/vscodium/key.pem;

    location / {
        proxy_pass http://127.0.0.1:8088;
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host \$host;
    }
}
EOF

# Activar el sitio, comprobar sintaxis y recargar Nginx
sudo ln -sf /etc/nginx/sites-available/vscodium /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```
*(Nota: Al entrar por primera vez a **`https://codium.local`**, deberás aceptar la excepción de seguridad en el navegador por ser autofirmado).*

---

#### Opción B: Usando Caddy (Certificados locales automáticos)

##### B.1. Instalación de Caddy (Debian / Ubuntu)
```bash
sudo apt update
sudo apt install -y debian-keyring debian-archive-keyring apt-transport-https curl gnupg
curl -1sLf 'https://cloudsmith.io' | sudo gpg --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
curl -1sLf 'https://cloudsmith.io' | sudo tee /etc/apt/sources.list.d/caddy-stable.list
sudo chmod o+r /usr/share/keyrings/caddy-stable-archive-keyring.gpg /etc/apt/sources.list.d/caddy-stable.list
sudo apt update && sudo apt install -y caddy
```

##### B.2. Configuración del `Caddyfile` y confianza del certificado
Caddy genera su propia Autoridad Certificadora (CA) local, firma el certificado automáticamente y configura los WebSockets sin líneas adicionales. Para agregar más sitios en el futuro, simplemente añades otro bloque `dominio.local { ... }`:

```bash
# 1. Escribir la configuración del sitio en el Caddyfile
sudo tee /etc/caddy/Caddyfile > /dev/null << 'EOF'
codium.local {
    tls internal
    reverse_proxy 127.0.0.1:8088
}
EOF

# 2. Recargar Caddy para que genere la CA local y el certificado del dominio
sudo systemctl reload caddy
```

* **Ubicación de los archivos generados (pertenecen al usuario `caddy`):**
  * **Certificados del sitio:** `/var/lib/caddy/.local/share/caddy/certificates/local/<dominio>/` (`<dominio>.crt` y `<dominio>.key`).
  * **Certificado raíz (CA local):** `/var/lib/caddy/.local/share/caddy/pki/authorities/local/root.crt`.

```bash
# 3. Instalar la CA real del servicio Caddy en el almacén de Debian
sudo cp /var/lib/caddy/.local/share/caddy/pki/authorities/local/root.crt /usr/local/share/ca-certificates/caddy-local.crt
sudo chmod 644 /usr/local/share/ca-certificates/caddy-local.crt
sudo update-ca-certificates
```

```bash
# 4. Instalar certificado en chrome o chromium

# Debemos darle permisos de lectura sino sera invisible a los ojos del navegador
sudo chmod 755 /var/lib/caddy /var/lib/caddy/.local /var/lib/caddy/.local/share /var/lib/caddy/.local/share/caddy /var/lib/caddy/.local/share/caddy/pki /var/lib/caddy/.local/share/caddy/pki/authorities /var/lib/caddy/.local/share/caddy/pki/authorities/local && sudo chmod 644 /var/lib/caddy/.local/share/caddy/pki/authorities/local/root.crt

# Configuracion > Seguridad > Gestion de Certificados > Certificados Locales > Instalados por ti > certificados de confianza > importar > /var/lib/caddy/.local/share/caddy/pki/authorities/local

```
> **Nota para Firefox en Linux:** Firefox usa su propio almacén de certificados independiente del sistema operativo. Para evitar el aviso *"No seguro"*, abre **`about:preferences#privacy`** → **Ver certificados...** → pestaña **Autoridades** → **Importar...** y selecciona `/usr/local/share/ca-certificates/caddy-local.crt` marcando *"Confiar en esta CA para identificar sitios web"*.


Acceso directo en el navegador: **`https://codium.local`** (sin advertencias de certificado).
