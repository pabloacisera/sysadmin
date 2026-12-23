# RB-004: Instalación Manual de Input Leap en Debian 12 desde Tarball

## Metadatos
* **ID / Caso:** `RB-004` · `input-leap` (Flujo Exploratorio)
* **Servicio afectado:** `input-leap` / `input-leaps` / `input-leapc`
* **Severidad:** Media
* **Tiempo estimado:** 20/30 Minutos
* **Permisos requeridos:** Acceso con privilegios `sudo`
* **Anterior:** N/A (inicio del flujo operativo de Input Leap)
* **Siguiente:** [`SOP-003`: Creación de servicio Systemd a nivel de usuario (servidor)](../sop/SOP-003-despliegue-servicio-user.md)
* **Relacionados:** [`SOP-007`: Cliente Input Leap en Linux](../sop/SOP-007-cliente-input-leap-linux.md), [Bitácora `2026-12-13`](../shift-logs/2026-12-13.md), [Guía: Instalación de aplicaciones en Debian (`.deb` vs `.tar.gz`)](../../docs/guides/software-installation.md), [Flujo: Input Leap](../../flow/input-leap-deployment.md)

---

## Disparador (Trigger)
* Necesidad de desplegar Input Leap en Debian 12 a partir del archivo empaquetado `input-leap-debian-12.tar.gz`, o resolución de errores por librerías compartidas faltantes (`libdns_sd.so.1`) y enlaces simbólicos rotos.

---

## Verificaciones previas
* Confirmar la existencia y el formato real del archivo descargado antes de extraerlo (el archivo puede no estar comprimido en formato `gzip` pese a la extensión):
  ```bash
  ls -la ~/Descargas/input-leap/
  file ~/Descargas/input-leap/input-leap-debian-12.tar.gz
  ```
* Verificar que no existan enlaces simbólicos previos o rotos en `/usr/local/bin`:
  ```bash
  ls -la /usr/local/bin/input-leap*
  ```

---

## Pasos de ejecución

1. **Mover el paquete al directorio `/opt`:**
   ```bash
   sudo mv ~/Descargas/input-leap /opt/input-leap
   ```

2. **Extraer el contenido sin forzar descompresión `gzip` (sin flag `-z`):**
   ```bash
   cd /opt/input-leap && sudo tar -xvf input-leap-debian-12.tar.gz
   ```

3. **Instalar la dependencia faltante de descubrimiento de red (Bonjour/Avahi):**
   ```bash
   sudo apt update && sudo apt install -y libavahi-compat-libdnssd1
   ```

4. **Crear enlaces simbólicos para los binarios (`input-leap`, `input-leaps`, `input-leapc`):**
   ```bash
   sudo ln -s /opt/input-leap/input-leap-debian-12/bin/* /usr/local/bin/
   ```

5. **Copiar recursos gráficos, manuales y lanzador `.desktop` al sistema:**
   ```bash
   sudo cp -r /opt/input-leap/input-leap-debian-12/share/* /usr/local/share/
   ```

6. **Actualizar la base de datos de aplicaciones del entorno de escritorio:**
   ```bash
   sudo update-desktop-database
   ```

7. **Eliminar el archivo empaquetado residual:**
   ```bash
   sudo rm /opt/input-leap/input-leap-debian-12.tar.gz
   ```

---

## Validación
* Ejecutar el comando de versión desde cualquier ruta y confirmar que no arroja errores de librerías compartidas:
  ```bash
  input-leap --version
  ```
* Abrir la interfaz gráfica (`input-leap`) y confirmar que carga en estado `Ready` mostrando la IP local del host (`192.168.1.10`) y el nombre de pantalla (`PabloSRV`).

---

## Rollback (Reversión)
* Eliminar los enlaces simbólicos creados en `/usr/local/bin/`:
  ```bash
  sudo rm /usr/local/bin/input-leap /usr/local/bin/input-leaps /usr/local/bin/input-leapc
  ```
* Eliminar los archivos copiados en `/usr/local/share/`:
  ```bash
  sudo rm /usr/local/share/applications/io.github.input_leap.input-leap.desktop
  sudo rm /usr/local/share/metainfo/io.github.input_leap.input-leap.appdata.xml
  sudo rm /usr/local/share/icons/hicolor/scalable/apps/io.github.input_leap.input-leap.svg
  sudo rm /usr/local/share/man/man1/input-leapc.1 /usr/local/share/man/man1/input-leaps.1
  ```
* Eliminar el directorio de instalación en `/opt` y actualizar la base de datos de aplicaciones:
  ```bash
  sudo rm -rf /opt/input-leap && sudo update-desktop-database
  ```
