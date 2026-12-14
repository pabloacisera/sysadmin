# Guía: Despliegue de Bliss OS (Android-x86) en Hardware Legacy

## Metadatos
* **Categoría:** `docs/guides/` · Sistemas Operativos / Virtualización y Dual-Boot
* **Relacionados:** [`SOP-005`: Despliegue de Bliss OS en Debian mediante GRUB](../../ops/sop/SOP-005-despliegue-bliss-os-grub.md)

---

## 1. ¿Qué es Bliss OS?
**Bliss OS** es una distribución de código abierto basada en el proyecto Android Open Source Project (AOSP) adaptada para ejecutarse de forma nativa en computadoras de escritorio y laptops con arquitectura **x86_64** (Intel y AMD).

### Características técnicas relevantes para hardware antiguo
* **Soporte gráfico (Mesa/Gallium3D):** Incorpora controladores de código abierto para gráficas integradas Intel y AMD Radeon antiguas (como la serie Radeon R3 / arquitectura GCN 2.0 en procesadores AMD Sempron AM1).
* **Traducción binaria ARM (`libhoudini` / `libndk`):** Permite ejecutar aplicaciones compiladas originalmente para teléfonos móviles (ARMv7/ARM64) sobre procesadores de PC (`x86_64`).
* **Selección de versión según hardware:** En equipos antiguos (como AMD Sempron 2650), las ramas **Bliss OS 14 (Android 11)** o **Bliss OS 15 (Android 12L)** ofrecen mayor estabilidad gráfica que las versiones recientes (Android 14+), evitando bloqueos en la inicialización de Vulkan/OpenGL.

---

## 2. Métodos de Instalación y Arranque

Existen dos enfoques principales para ejecutar o instalar Bliss OS sin comprometer un sistema operativo principal ya existente:

| Método | Medio requerido | Impacto en disco | Persistencia de datos |
| :--- | :--- | :--- | :--- |
| **Arranque por USB (Live / Instalador)** | Pendrive (mín. 4 GB) | Ninguno (en modo Live) o particionado completo | No (en modo Live puro) |
| **Frugal Install (Desde disco vía GRUB)** | Ninguno (usa el disco interno) | Crea una carpeta (`/blissos`) sin reparticionar | Sí, mediante archivo contenedor `data.img` |

---

### Método A: Instalación y prueba tradicional con Pendrive (USB)
Ideal cuando se dispone de una unidad flash libre o se desea probar el sistema en múltiples equipos.

1. **Preparación del medio:**
   * Descargar la imagen `.iso` oficial (variante `Generic`, evitando compilaciones `Surface`) desde el repositorio de SourceForge de Bliss OS.
   * Verificar la integridad del archivo descargado comparándolo con su checksum SHA-256 (`sha256sum -c <imagen>.iso.sha256`). En este repositorio los checksums se conservan en `resources/` aunque el ISO no se versione.
   * Grabar la imagen en un pendrive utilizando **Ventoy** (recomendado, permite copiar la `.iso` directamente), **Rufus** (en Windows) o el comando `dd` / **BalenaEtcher** (en Linux).
2. **Arranque desde BIOS/UEFI:**
   * Reiniciar el equipo, ingresar al menú de arranque (*Boot Menu*, habitualmente `F8`, `F11` o `F12`) y seleccionar la unidad USB.
3. **Modos de ejecución:**
   * **Live CD - Run Bliss-OS without installation:** Carga el sistema íntegramente en la memoria RAM. Permite validar aceleración gráfica, audio y conectividad de red antes de realizar cambios en el almacenamiento.
   * **Installation:** Inicia el instalador clásico en modo texto para formatear una partición dedicada (`ext4`) e instalar el sistema de forma permanente.

---

### Método B: Instalación sin Pendrive ("Frugal Install" mediante GRUB)
El término *Frugal Install* consiste en extraer los archivos esenciales del sistema desde la imagen `.iso` hacia un directorio común dentro de una partición Linux existente, delegando el arranque al gestor **GRUB** de Debian.

#### Arquitectura del arranque sin USB
Cuando una PC enciende, el firmware no puede leer directamente el interior de un archivo `.iso` almacenado en el disco. Para resolverlo, se extraen cuatro componentes clave hacia un directorio raíz (ej. `/blissos`):
1. `kernel`: El núcleo Linux modificado para Android.
2. `initrd.img`: El sistema de archivos inicial en memoria que monta el hardware.
3. `ramdisk.img`: La estructura base del entorno Android.
4. `system.sfs` (o `system.img`): La imagen comprimida de solo lectura con todo el sistema operativo y aplicaciones base.

#### Persistencia sin particionar (`data.img`)
Por defecto, el arranque desde carpeta funciona en modo *Live* (los cambios se pierden al reiniciar). Para conservar aplicaciones, cuentas y configuraciones sin crear nuevas particiones en el disco duro, se genera un archivo vacío formateado en `ext4` llamado `data.img` dentro de `/blissos`. Al iniciar, el `initrd` detecta este archivo y lo monta automáticamente como la partición `/data` de Android.

---

## 3. Parámetros de Kernel útiles para Troubleshooting
Si el equipo presenta pantalla negra o fallos de video tras seleccionar Bliss OS en el menú de arranque, se pueden añadir los siguientes parámetros en la línea `linux` de GRUB:

* `nomodeset`: Desactiva la carga temprana de controladores gráficos KMS (útil si el sistema se congela antes de mostrar el logo de arranque).
* `androidboot.selinux=permissive`: Evita bloqueos por políticas de seguridad SELinux en hardware no estándar.
* `HWACCEL=0`: Fuerza el renderizado por software (CPU) si la tarjeta gráfica integrada no soporta la versión de OpenGL requerida.
