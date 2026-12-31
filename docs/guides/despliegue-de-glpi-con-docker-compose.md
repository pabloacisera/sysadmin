# Despliegue de GLPI con Docker Compose

Guía práctica para levantar una instancia funcional de **GLPI** (gestión de servicios IT, inventario y mesa de ayuda) en un servidor o máquina virtual Linux utilizando contenedores como entorno de ejecución aislado.

## Metadatos

* **Tipo:** Guía práctica de despliegue (`docs/guides/`)
* **Relacionados:** [ITSM, ITIL y Gestión de Tickets](../modulo1/08-itsm-itil-y-tickets.md), [Flujo: GLPI Access denied en DB](../../flow/glpi-db-access-denied.md), [RB-005: Error Access Denied en DB](../../ops/runbooks/RB-005-error-permisos-bd-glpi.md)
* **Sistema operativo objetivo:** Debian / Ubuntu Server (64 bits)

---

## Estructura de directorios en el host

Todo el proyecto queda autocontenido en `/opt/glpi`:

```text
/opt/glpi/
├── docker-compose.yml       # Orquestación de los 3 servicios y volúmenes
├── .env                     # Credenciales y variables de entorno (no subir a Git)
└── nginx/
    └── default.conf         # Reverse proxy hacia GLPI
```

---

## Paso 0: Instalar Docker y Docker Compose (Prerrequisito)

Si el servidor todavía no tiene Docker instalado, ejecutar los siguientes comandos en Debian/Ubuntu para instalar el motor oficial y el plugin `docker compose`:

```bash
# 0. Instalar dependencias y clave GPG oficial de Docker
# 1. Eliminar paquetes no oficiales que puedan generar conflicto
sudo apt remove -y $(dpkg --get-selections docker.io docker-compose docker-doc docker-buildx podman-docker containerd runc 2>/dev/null | cut -f1)

# 2. Agregar la clave GPG oficial de Docker para Debian
sudo apt update
sudo apt install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# 3. Agregar el repositorio oficial de Docker (formato DEB822 para Debian)
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/debian
Suites: $(. /etc/os-release && echo "$VERSION_CODENAME")
Components: stable
Signed-By: /etc/apt/keyrings/docker.asc
EOF

# 4. Instalar Docker Engine, CLI, containerd, Buildx y Docker Compose
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# 5. Habilitar el servicio y verificar instalación
sudo systemctl enable --now docker
sudo docker compose version
```

*(Opcional)* Para ejecutar `docker` sin anteponer `sudo` cada vez:

```bash
sudo usermod -aG docker $USER
newgrp docker
```

---

## Paso 1: Preparación del entorno

Crear la estructura de carpetas en el servidor Linux y posicionarse dentro del directorio de trabajo:

```bash
sudo mkdir -p /opt/glpi/nginx
cd /opt/glpi
```

---

## Paso 2: Variables de entorno (`.env`)

Crear el archivo `/opt/glpi/.env` con las contraseñas de la base de datos, zona horaria y puerto de publicación:

```bash
cat << 'EOF' > /opt/glpi/.env
TZ=America/Argentina/Buenos_Aires

# Base de datos MariaDB
MYSQL_ROOT_PASSWORD=CambiaEstaClaveRootSegura2026!
MYSQL_DATABASE=glpidb
MYSQL_USER=glpiuser
MYSQL_PASSWORD=CambiaEstaClaveGLPI2026!

# Puerto expuesto en el host para Nginx
GLPI_HTTP_PORT=8080
EOF
```

> **Importante:** Si versionás este proyecto en Git, agregá `.env` a tu `.gitignore` para no exponer credenciales.

---

## Paso 3: Configuración de Nginx (`nginx/default.conf`)

Nginx actúa como puerta de entrada HTTP, permite subir archivos adjuntos de hasta 50 MB en los tickets y reenvía el tráfico al contenedor de GLPI.

Crear `/opt/glpi/nginx/default.conf`:

```bash
cat << 'EOF' > /opt/glpi/nginx/default.conf
# Se abre un bloque se server host o servidor virtual
server {
    # Puerto donde la aplicacion escuchara peticiones
    # 80 para http y 443 para https
    listen 80;
    
    # Nombre que tiene el servidor y que el usuario debe colocar en el navegador
    server_name glpi;
    
    # Por defecto nginx bloquea todo archivo superior a 1MB que intentemos subir, incluyendo el cuerpo la petición
    client_max_body_size 150M;
    
    # Comportamiento cuando se visita la rutas de la app
    location / {
        # En lugar de buscar un archivo, proxy_pass reenvia la petición a otro servidor
        proxy_pass http://glpi-app:80
        # Especifica desde donde se escribe(cliente)
        proxy_set_header Host $host;
        # IP del cliente
        proxy_set_header X-Real-IP $remote_addr;
        # Clientes intermediarios antes de llegar al puerto 80 se pierde sin esta opción(ej: cloudflare)
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        # La app se asegura que la comunicación es seguro, sino rechazaria el http
        proxy_set_header X-Forwarded-Proto $scheme;    
    }
}
EOF
```

---

## Paso 4: Orquestación con `docker-compose.yml`

Crear `/opt/glpi/docker-compose.yml` definiendo los tres servicios (`glpi-db`, `glpi-app`, `glpi-web`), su red interna y los volúmenes persistentes:

```bash
cat << 'EOF' > /opt/glpi/docker-compose.yml
services:
  glpi-db:
    image: mariadb:10.11
    container_name: glpi-db
    restart: unless-stopped
    environment:
      TZ: ${TZ}
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}
      MYSQL_DATABASE: ${MYSQL_DATABASE}
      MYSQL_USER: ${MYSQL_USER}
      MYSQL_PASSWORD: ${MYSQL_PASSWORD}
    volumes:
      - glpi_db_data:/var/lib/mysql
    command: --character-set-server=utf8mb4 --collation-server=utf8mb4_unicode_ci
    networks:
      - glpi-net
    healthcheck:
      test: ["CMD", "healthcheck.sh", "--connect", "--innodb_initialized"]
      interval: 10s
      timeout: 5s
      retries: 5

  glpi-app:
    image: diouxx/glpi:latest
    container_name: glpi-app
    restart: unless-stopped
    depends_on:
      glpi-db:
        condition: service_healthy
    environment:
      TIMEZONE: ${TZ}
    volumes:
      - glpi_files:/var/www/html/glpi
    networks:
      - glpi-net

  glpi-web:
    image: nginx:alpine
    container_name: glpi-web
    restart: unless-stopped
    depends_on:
      - glpi-app
    ports:
      - "127.0.0.1:${GLPI_HTTP_PORT}:80"
    volumes:
      - ./nginx/default.conf:/etc/nginx/conf.d/default.conf:ro
    networks:
      - glpi-net

volumes:
  glpi_db_data:
  glpi_files:

networks:
  glpi-net:
    driver: bridge
EOF
```

> **Nota de acceso por red:** El puerto se publica en `127.0.0.1:8080` para que solo sea accesible localmente o mediante un túnel seguro (por ejemplo, Cloudflare Tunnel o Tailscale) o un reverse proxy principal. Si el laboratorio corre en una VM local y necesitás acceder desde otra PC de la LAN, reemplazá `"127.0.0.1:${GLPI_HTTP_PORT}:80"` por `"${GLPI_HTTP_PORT}:80"`.

---

## Paso 5: Levantar los contenedores y validar

1. Iniciar el stack en segundo plano (la primera vez descargará las imágenes y los archivos de GLPI, por lo que puede demorar 1 a 2 minutos):

   ```bash
   cd /opt/glpi
   docker compose up -d
   ```

2. Verificar que los 3 contenedores estén activos (`Up` / `healthy`):

   ```bash
   docker compose ps
   ```

3. Probar la respuesta HTTP desde Nginx:

   ```bash
   curl -I http://127.0.0.1:8080
   ```

   *(Debe responder `HTTP/1.1 200 OK` o `302 Found` redirigiendo al asistente de instalación).*

En navegador, el resultado esperado es:

<img src="../../statics/img/inicio_glpi.png" width="900">

Una vez concluida la instalacion de manera existosa nos mostrara datos que es conveniente almacenar en lugar seguro:

<img src="../../statics/img/config-completa.png" width="900">

---

## Paso 6: Asistente web de inicialización (Post-Despliegue)

Ingresar desde el navegador a `http://localhost:8080` (o a `http://<IP_DE_LA_VM>:8080` si se publicó en la LAN) y completar el asistente:

1. **Idioma:** Seleccionar `Español (América Latina)` o `Español (España)`.
2. **Tipo de instalación:** Elegir **Instalar**.
3. **Verificación de requisitos:** Confirmar que todas las extensiones PHP y permisos aparecen en verde.
4. **Conexión a la base de datos:**
   * **Servidor SQL:** `glpi-db`
   * **Usuario SQL:** `glpiuser`
   * **Contraseña SQL:** la definida en `.env` (`CambiaEstaClaveGLPI2026!`)
   * Seleccionar la base de datos `glpidb` y continuar hasta finalizar.
   > **Importante:** Elegir **"Seleccionar una base de datos existente"** (la definida en `${MYSQL_DATABASE}`, ej. `glpidb`). **No** usar "Crear una nueva base de datos": el usuario `${MYSQL_USER}` creado por MariaDB solo tiene privilegios sobre `${MYSQL_DATABASE}` y la creación de otra base falla con `Access denied` (ver [RB-005](../../ops/runbooks/RB-005-error-permisos-bd-glpi.md) / [INC-2026-15](../../ops/incidents/inc-2026-15-glpi-db-access-denied.md)).
5. **Credenciales iniciales generadas por defecto:**
   * `glpi` / `glpi` *(Super-Admin)*
   * `tech` / `tech` *(Técnico)*
   * `normal` / `normal` *(Usuario estándar)*
   * `post-only` / `postonly` *(Usuario final / Self-Service)*

---

## Seguridad post-instalación (Obligatorio)

Una vez dentro del panel como administrador (`glpi`), ejecutar inmediatamente estas dos acciones de endurecimiento (*hardening*):

1. **Cambiar las contraseñas por defecto:** Ir a **Administración > Usuarios** y modificar las claves de los 4 usuarios iniciales (o deshabilitar los que no se utilicen).
2. **Eliminar el instalador web:** Borrar el directorio `install` dentro del contenedor para cerrar el vector de reinstalación remota:

   ```bash
   docker exec glpi-app rm -rf /var/www/html/glpi/install
   ```

---

## Comandos frecuentes de operación y consulta

* **Ver logs en tiempo real de Nginx y GLPI:**

  ```bash
  cd /opt/glpi && docker compose logs -f glpi-web glpi-app
  ```

* **Detener o reiniciar el stack completo:**

  ```bash
  cd /opt/glpi && docker compose restart
  ```

* **Ejecutar manualmente las tareas programadas (cron de GLPI):**

  ```bash
  docker exec -u www-data glpi-app php /var/www/html/glpi/front/cron.php
  ```

* **Generar un backup rápido de la base de datos (`mariadb-dump`):**

  ```bash
  cd /opt/glpi && source .env && docker exec glpi-db mariadb-dump -u root -p"$MYSQL_ROOT_PASSWORD" glpidb > backup_glpi_$(date +%F).sql
  ```

* **Tipos de acceso**: 

| Cuenta por defecto | Perfil en GLPI | Interfaz que ve | Rol en la operación |
| :--- | :--- | :--- | :--- |
| **`post-only` / `postonly`** | *Self-Service* | **Simplificada** (Portal usuario) | **Usuario final:** abre tickets (`INC` o `REQ`), responde seguimientos y valida el cierre. |
| **`normal` / `normal`** | *Observer / Normal* | **Estándar** (muy recortada) | **Usuario interno / Auditor:** consulta activos y estado de tickets sin capacidad de resolver ni configurar. |
| **`tech` / `tech`** | *Technician* | **Estándar** (operativa) | **Soporte N1 / N2:** recibe tickets, cambia estados, documenta tareas, vincula activos de la CMDB y cierra casos. |
| **`glpi` / `glpi`** | *Super-Admin* | **Estándar** (total) | **Administrador ITSM:** crea categorías ITIL, reglas de negocio, grupos N1/N2, SLAs y usuarios. |