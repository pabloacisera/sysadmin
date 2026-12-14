# SOP-005: Despliegue de Bliss OS 14 en Dual-Boot mediante GRUB (Sin Pendrive)

## Metadatos
* **ID / Caso:** `SOP-005` · `bliss-os` / `grub` (Despliegue en Hardware Legacy)
* **Alcance:** Equipos x86_64 con Debian y GRUB2 operativo; instalación *Frugal* sin reparticionar el disco.
* **Anterior:** N/A
* **Siguiente:** N/A
* **Relacionados:** [`Guía: Despliegue de Bliss OS (Android-x86) en Hardware Legacy`](../../docs/guides/bliss-os-x86-deployment.md)

---

## Propósito y alcance
* Estandarizar el despliegue de un entorno Android (`Bliss OS 14 x86_64`) en modo *Frugal Install* sobre un host Debian existente, utilizando el gestor de arranque **GRUB** sin necesidad de medios USB externos ni modificación de la tabla de particiones del disco.

## Prerrequisitos
* Sistema operativo host **Debian** con gestor de arranque **GRUB2** operativo.
* Imagen oficial `Bliss-v14.x-x86_64-OFFICIAL-*.iso` descargada en el directorio `~/Descargas/`.
* Espacio libre disponible en la partición raíz (`/`):
  * Mínimo **3 GB** para extracción de archivos base del sistema.
  * Espacio adicional opcional (ej. **8 GB – 16 GB**) si se habilitará almacenamiento persistente (`data.img`).
* Acceso a terminal con privilegios `sudo`.

---

## Procedimiento estándar

1. **Crear el directorio destino en la raíz del sistema:**
   ```bash
   sudo mkdir -p /blissos
   ```

2. **Montar temporalmente la imagen ISO y extraer los binarios de arranque:**
   ```bash
   sudo mount -o loop ~/Descargas/Bliss-v14*.iso /mnt
   sudo cp /mnt/kernel /mnt/initrd.img /mnt/ramdisk.img /mnt/system.* /blissos/
   sudo umount /mnt
   ```

3. **(Opcional) Crear contenedor de almacenamiento persistente (`data.img`):**
   * *Nota:* Omitir este paso si solo se requiere ejecución en modo *Live* volátil en memoria RAM. Para asignar 8 GB de almacenamiento persistente para apps y configuraciones:
   ```bash
   sudo truncate -s 8G /blissos/data.img
   sudo mkfs.ext4 -F /blissos/data.img
   ```

4. **Registrar la entrada de arranque personalizada en GRUB:**
   * Añadir la definición del menú al archivo `/etc/grub.d/40_custom`:
   ```bash
   sudo tee -a /etc/grub.d/40_custom > /dev/null << 'EOF'

   menuentry "Bliss OS 14 (Desde Disco)" {
       search --set=root --file /blissos/kernel
       linux /blissos/kernel root=/dev/ram0 androidboot.selinux=permissive SRC=/blissos
       initrd /blissos/initrd.img
   }
   EOF
   ```

5. **Regenerar el archivo de configuración activo de GRUB:**
   ```bash
   sudo update-grub
   ```

6. **Limpieza de archivos temporales (Opcional):**
   * Una vez verificada la copia en `/blissos/`, eliminar la imagen original para recuperar espacio en disco:
   ```bash
   rm -f ~/Descargas/Bliss-v14*.iso
   ```

7. **Reiniciar el sistema e iniciar Bliss OS:**
   ```bash
   sudo reboot
   ```
   * En el menú de GRUB, seleccionar **Bliss OS 14 (Desde Disco)** y presionar `Enter`.

---

## Criterios de cierre / Auditoría
* Confirmar antes del reinicio que la entrada fue compilada correctamente en la configuración final de GRUB ejecutando:
  ```bash
  grep -A 4 "Bliss OS 14" /boot/grub/grub.cfg
  ```
* Validar que el directorio `/blissos/` contenga los 4 archivos esenciales (`kernel`, `initrd.img`, `ramdisk.img`, `system.sfs` o `system.img`) mediante `ls -lh /blissos/`.
* Confirmar tras el reinicio que Bliss OS carga el entorno gráfico sin bloqueos de video y mantiene el arranque de Debian intacto al volver a reiniciar.

---

## Desinstalación / Limpieza (En caso de retiro)
1. Eliminar el directorio `/blissos` del sistema:
   ```bash
   sudo rm -rf /blissos
   ```
2. Editar `/etc/grub.d/40_custom` para borrar el bloque `menuentry "Bliss OS 14 (Desde Disco)"` y actualizar GRUB:
   ```bash
   sudo nano /etc/grub.d/40_custom
   sudo update-grub
   ```
