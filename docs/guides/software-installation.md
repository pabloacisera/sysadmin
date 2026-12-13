# Instalación de aplicaciones en Debian: `.deb` vs `.tar.gz`

En Debian las aplicaciones suelen descargarse en dos formatos principales:
* **`.deb` (Paquete instalable):** Es un paquete gestionado por el sistema (`apt` / `dpkg`). Al instalarlo, coloca los binarios en sus rutas por defecto, resuelve dependencias, crea el acceso directo en el menú gráfico y actualiza la base de datos de aplicaciones automáticamente.
* **`.tar.gz` (Archivo comprimido):** Contiene la aplicación empaquetada sin instalador. Como administradores, debemos realizar manualmente cada paso según el tipo de programa (Escritorio, CLI o Servicio Web).

---

## Caso 1: Aplicaciones de Escritorio (`.tar.gz` con interfaz gráfica)

1. **Descompresión:** `tar` empaqueta y `gzip` comprime (equivalente a un `.zip`).
2. **Ubicación:** Mover la carpeta descomprimida a `/opt` (directorio estándar para software de terceros).
3. **Enlace simbólico:** Vincular el binario desde `/opt` hacia `/usr/local/bin` (incluido en el `$PATH`) para poder ejecutarlo desde la terminal.
4. **Acceso directo gráfico:** Crear un archivo `.desktop` en `/usr/share/applications/` con su ruta e ícono.
5. **Actualizar caché:** Refrescar la base de datos del menú de aplicaciones.

```bash
# 1. Descomprimir el paquete
tar -xzvf archivo.tar.gz

# 2. Mover la carpeta extraída a /opt (renombrándola a algo limpio)
sudo mv carpeta-extraida /opt/mi-app

# 3. Asegurar permisos de ejecución en el binario principal
sudo chmod +x /opt/mi-app/ejecutable

# 4. Crear enlace simbólico en /usr/local/bin
sudo ln -s /opt/mi-app/ejecutable /usr/local/bin/mi-app

# 5. Crear el archivo .desktop para el menú gráfico
sudo tee /usr/share/applications/mi-app.desktop > /dev/null << 'EOF'
[Desktop Entry]
Name=Mi Aplicación
Comment=Descripción de la aplicación
Exec=/usr/local/bin/mi-app
Icon=/opt/mi-app/icono.png
Terminal=false
Type=Application
Categories=Development;Utility;
EOF

# 6. Actualizar la base de datos de aplicaciones gráficas
sudo update-desktop-database /usr/share/applications
```

---

## Caso 2: Aplicaciones CLI (Solo línea de comandos)
Al no tener interfaz gráfica ni ícono, se omite el archivo `.desktop`:

```bash
sudo mv carpeta-cli /opt/vscodium-cli
sudo ln -s /opt/vscodium-cli/codium /usr/local/bin/codium-cli
```
