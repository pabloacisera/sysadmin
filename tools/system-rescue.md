## SystemRescue

Es una distribución basada en linux que sirve para reparar sistemas operativos dañados. Corré directamente en la memoria ram, sin instalarse en disco y permite:

1. rescatar archivos: si el sistema operativo no inicia podemos ingresar y recuperar archivos y configuracion antes de borrar y volver a instalar

2. reparar el arranque: solucionar problemas con el gestor de arranque(grub o uefi)

3. reestablecer contraseñas

4. clonar y hacer copías de seguridad


Dentro encontraremos una de las herramientas mas importantes, que es gparted(gnome partition editor) programa para gestionar espacios de tus unidades de almacenamiento, permite:

1. crear y borrar particiones

2. redimensionar y mover

3. formatear el sistema de archivos(soporta NFTS, FAT32, exFAT, ext4, Btrfs)

4. reparar errores logicos

5. clonar particiones

---

## Discos y particiones en SystemRescue

| Comando | Función |
| --- | --- |
| `lsblk -f` | Sirve para verificar discos, particiones y sistemas de archivos en formato de árbol. |
| `sudo blkid /dev/<particion>` | Muestra los metadatos, el tipo de sistema de archivos y su identificador (UUID). |
| `sudo fdisk -l /dev/<disco>` | Muestra la tabla de particiones, sectores, tamaño e identificador del disco. |

### 1. Nomenclatura y sistemas de archivos
* **Discos y particiones:** Generalmente los discos SATA/USB se denominan `sd` + letra (`sda`, `sdb`, `sdc`), y sus particiones se enumeran (`sda1`, `sda2`, `sdb1`, `sdb2`). *(Nota: Si es un disco NVMe moderno, se llama `nvme0n1` y sus particiones `nvme0n1p1`, `nvme0n1p2`).*
* **Sistemas de archivos:** Es la estructura en la que se registran los archivos, usuarios y permisos:
  * **Linux:** Lo habitual es `ext4` (además de `swap`, que es memoria virtual de intercambio y no guarda archivos).
  * **Windows:** Lo habitual es `ntfs`.
  * **Memorias USB / Externos:** Se usa `fat32` para unidades pequeñas o compatibilidad básica, y `exfat` para pendrives o discos externos grandes (superiores a 4 GB / 8 GB) sin límite de tamaño por archivo.

### 2. Inspección profunda y lectura de la tabla (`fdisk`)
Cuando ejecutamos `sudo fdisk -l /dev/<disco/particion>`, obtenemos la geometría del disco (tamaño total, cantidad de sectores e identificador) seguida de una tabla que detalla cómo está dividido el espacio físico:

| Device | Boot | Start | End | Sectors | Size | Id | Type |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `/dev/sda3p1` | | 2 | 97089537 | 97089536 | 46.3GB | 83 | Linux |
| `/dev/sda3p2` | | 97089538 | 102400001 | 5310464 | 2.5GB | 5 | Extended |

#### ¿Qué significa cada columna?
* **Device (Dispositivo):** El nombre de la partición. En este caso aparecen `p1` y `p2` dentro de `sda3`, lo que indica que `sda3` contiene una tabla de particiones anidada (muy común en discos de máquinas virtuales).
* **Boot (Arranque):** Si tiene un asterisco (`*`), indica que la partición está marcada como arrancable (bootable). Si está vacío, no tiene marca de arranque.
* **Start (Inicio):** El número de sector físico exacto donde empieza la partición.
* **End (Fin):** El número de sector físico exacto donde termina la partición. *(Nota cómo `sda3p2` empieza en el sector `97089538`, justo uno después de donde termina `sda3p1` en `97089537`).*
* **Sectors (Sectores):** La cantidad total de sectores que ocupa la partición (`End - Start + 1`). Cada sector suele medir 512 bytes.
* **Size (Tamaño):** El espacio total legible para humanos (resultado de multiplicar los sectores por 512 bytes).
* **Id (Identificador hexadecimal):** Un código numérico de dos dígitos (en formato MBR) que le dice al sistema operativo qué función cumple esa partición:
  * **`83`:** Partición nativa de Linux (donde suele ir el sistema `ext4` y tus archivos).
  * **`5`:** Partición extendida (no guarda archivos directamente, sino que sirve como "caja" o contenedor para crear particiones lógicas adentro, como la `swap`).
  * *(Otros códigos comunes: `7` para Windows NTFS/exFAT, `82` para Linux Swap, `c` para FAT32).*
* **Type (Tipo):** La traducción en texto del código **Id** (por ejemplo, `Linux` para el `83` y `Extended` para el `5`).

* **Dispositivos virtuales (`loop0` + `squashfs`):** Al ejecutar `lsblk -f` en un sistema en vivo como SystemRescue, verás una unidad llamada `loop0` con sistema de archivos `squashfs` (versión 4.0). No es un disco físico: es el archivo comprimido de solo lectura que contiene al propio SystemRescue cargado en la memoria RAM. Se debe ignorar.

---

---

## Montaje y Extracción de Archivos (Backups y Rescate)

### 1. Reglas de seguridad al operar en Live
* **Puntos de montaje estándar:** Utilizar `/mnt/origen` para la partición del equipo intervenido y `/mnt/destino` para el disco externo USB de respaldo.
* **Almacenamiento en RAM (`/root/`):** Es completamente volátil; todo archivo copiado dentro de carpetas locales de SystemRescue se pierde al apagar o reiniciar el equipo.
* **Montaje en Solo Lectura (`-o ro`):** Obligatorio cuando el disco presenta fallas físicas, errores SMART o corrupción de sistema, evitando escrituras accidentales que dañen aún más los datos.
* **Prohibición de desconexión en caliente:** Nunca desconectar ni conectar discos internos SATA o NVMe con el equipo encendido (salvo bahías *Hot-Swap* de servidor); apagar siempre con `poweroff` antes de manipular hardware.

### 2. Comandos clave de montaje y copia

| Comando | Función |
| :--- | :--- |
| `mount -o ro,noload /dev/<particion> /mnt/origen` | Monta una partición dañada o con hibernación en modo estricto de solo lectura. |
| `rsync -avh --progress /mnt/origen/ /mnt/destino/` | Copia archivos preservando permisos, fechas y mostrando el progreso real de transferencia. |
| `scp -r /mnt/origen/ usuario@<IP>:/ruta/destino/` | Envía archivos por red vía SSH cuando no se dispone de un disco externo USB. |
| `sync && umount /mnt/origen /mnt/destino` | Vacía la caché de escritura en disco y desmonta las unidades de forma segura antes de retirarlas. |
