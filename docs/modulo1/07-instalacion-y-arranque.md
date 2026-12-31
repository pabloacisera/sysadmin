# Instalación y arranque

Qué pasa desde que se enciende una computadora hasta que se puede usar, y cómo instalar un sistema operativo. Conviene leer antes [Sistemas operativos](./06-sistemas-operativos.md).

## Metadatos
* **Módulo:** 1 (Fundamentos, hardware, sistemas y operación)
* **Lección:** 07 de 09
* **Relacionados:** [Glosario](../glosario.md#términos), [06 · Sistemas operativos](./06-sistemas-operativos.md), guía [Instalación de software](../guides/software-installation.md), herramienta [SystemRescue](../../tools/system-rescue.md)

> **Navegación del módulo:** ← [06 · Sistemas operativos](./06-sistemas-operativos.md) · [Índice del módulo](./README.md) · [08 · ITSM, ITIL y Gestión de Tickets](./08-itsm-itil-y-tickets.md) →

## Mapa rápido

| Parte | Qué responde |
|---|---|
| 1. Conceptos previos | Qué significa cada palabra que vamos a usar |
| 2. El arranque | Qué ocurre al encender, paso a paso |
| 3. Variaciones | Por qué no todos los equipos arrancan igual |
| 4. Preparar el USB | Cómo conseguir un instalador |
| 5. Instalar | Qué decidir y qué hacer |
| 6. Cuando no arranca | Cómo encontrar la falla |
| 7. Práctica | Cómo probar sin riesgo |

## 1. Conceptos previos

### El problema del arranque

Al encender, la RAM está vacía. El sistema operativo está guardado en el disco, pero la CPU solo ejecuta instrucciones que pueda leer directamente, y todavía no sabe usar ese disco. ¿Quién carga el sistema?

Un programa pequeño que viene grabado en la placa madre. Ese programa busca otro, y ese carga al sistema. A esta cadena se la llama **arranque** o *boot*.

### Las piezas

| Concepto | Qué es | Comparación |
|---|---|---|
| Firmware | Programa grabado en un chip de la placa. Es lo primero que se ejecuta. Puede ser **BIOS** (antiguo) o **UEFI** (actual) | El portero que abre el edificio |
| Disco | Donde se guardan el sistema y los archivos (SSD o HDD) | Un depósito |
| Partición | División del disco que se trata como un espacio separado | Una sección del depósito |
| Tabla de particiones | Índice que dice dónde empieza y termina cada partición. Hay dos formatos: **MBR** (antiguo) y **GPT** (actual) | El plano del depósito |
| Sistema de archivos | La forma de organizar archivos dentro de una partición (NTFS, ext4, FAT32) | El sistema de estanterías y etiquetas |
| Gestor de arranque | Programa que carga el sistema operativo (GRUB, Windows Boot Manager) | Quien va a buscar al encargado |
| Kernel | El núcleo del sistema operativo | El encargado que dirige todo |
| Driver | Programa que permite al kernel usar un dispositivo | El manual de una máquina |
| Servicio | Programa que trabaja en segundo plano | El personal de cada área |

**Formatear** es crear un sistema de archivos en una partición. Se pierde el acceso a lo que había. **Montar** es hacer que un sistema de archivos quede accesible para usarlo.

## 2. El arranque, paso a paso

```mermaid
flowchart TD
  A[1. Encendido: llega energía] --> B[2. La CPU ejecuta el firmware]
  B --> C[3. El firmware revisa el hardware]
  C --> D[4. Busca desde dónde arrancar]
  D --> E[5. Gestor de arranque]
  E --> F[6. Kernel]
  F --> G[7. Servicios]
  G --> H[8. Inicio de sesión y escritorio]
```

| Paso | Qué pasa | Qué ve el usuario | Si falla |
|---|---|---|---|
| 1. Encendido | La fuente entrega energía y avisa a la placa cuando es estable (señal *Power Good*) | Luces y ventiladores | No enciende nada |
| 2. Firmware | La CPU empieza a ejecutar el programa del chip de la placa | Pantalla negra | Pantalla negra |
| 3. Revisión (POST) | El firmware prepara la RAM y comprueba lo básico | Logo del fabricante | Pitidos, luces o códigos de error |
| 4. Selección | Según un orden configurado, elige disco, USB o red | Menú de arranque, si se pide con una tecla | "No bootable device" |
| 5. Gestor | Localiza el kernel y lo copia a la RAM | A veces un menú para elegir sistema | Pantalla `grub rescue>` o error de arranque |
| 6. Kernel | Toma el control, carga drivers y monta la partición del sistema | Logo del sistema o mensajes de texto | *Kernel panic* o pantalla azul |
| 7. Servicios | Se inicia el primer proceso y este pone en marcha los demás (red, registros, etc.) | Animación de carga | Demoras o modo de emergencia |
| 8. Sesión | El usuario se identifica y se carga su entorno | Login y luego escritorio o consola | Contraseña rechazada o pantalla negra |

La idea central: **cada paso solo necesita saber cargar al siguiente**. Para diagnosticar, hay que descubrir hasta dónde llegó.

## 3. Por qué no todos arrancan igual

### Según el firmware: BIOS o UEFI

- **BIOS (*legacy*)** lee el primer bloque del disco, llamado MBR, donde hay un código diminuto que continúa la cadena.
- **UEFI** entiende archivos: abre una partición especial llamada **ESP**, de formato FAT32, y ejecuta desde allí el gestor de arranque (un archivo `.efi`).

Normalmente UEFI va con discos GPT y BIOS con discos MBR. Si un sistema se instaló en un modo y el equipo intenta arrancar en el otro, puede no encontrarlo.

**Secure Boot** es una función de UEFI que comprueba la **firma digital** de lo que arranca, una especie de sello que prueba quién lo publicó y que no fue modificado.

### Según el sistema operativo

| Paso | Linux (ejemplo habitual) | Windows |
|---|---|---|
| Gestor | GRUB | Windows Boot Manager (`bootmgfw.efi`), que carga `winload.efi` |
| Kernel | `vmlinuz` | `ntoskrnl.exe` |
| Primer proceso de usuario | `systemd` | `smss.exe` |
| Inicio de sesión | Consola o pantalla gráfica | `winlogon` |
| Escritorio | GNOME, KDE u otro; un servidor suele no tener | `explorer.exe` |

En Linux, GRUB carga además el **initramfs**: un pequeño sistema temporal en RAM que trae los drivers necesarios para llegar al disco real.

### Según el equipo o arquitectura

La **arquitectura** es el juego de instrucciones que entiende la CPU. Un programa hecho para una no corre directamente en otra. Las principales son **x86-64** (la mayoría de PC y servidores; también llamada `amd64`) y **ARM64** (teléfonos, Raspberry Pi, Mac con Apple Silicon, algunos servidores).

| Equipo | Particularidad |
|---|---|
| PC x86-64 | Muy estandarizada: un instalador sirve para muchos modelos |
| Raspberry Pi | Arranca con un cargador propio de la placa, normalmente desde una microSD |
| Teléfono Android | El cargador viene con el fabricante y suele estar bloqueado |
| Mac Apple Silicon | Usa la cadena de arranque de Apple (iBoot) |
| Máquina virtual | El firmware es simulado por el programa de virtualización |
| Arranque por red (PXE) | El cargador se descarga de un servidor; útil para instalar muchos equipos |

## 4. Preparar el USB de instalación

- **ISO:** un archivo que es la copia de un disco de instalación.
- **USB booteable:** un pendrive preparado para que el firmware pueda arrancar desde él. Copiar la ISO como un archivo común **no sirve**.
- **Modo Live:** probar el sistema desde el USB sin instalarlo.

### Pasos

1. **Descargar** la ISO del sitio oficial, de la arquitectura correcta.
2. **Verificar** que llegó completa. Un **hash** es una huella calculada a partir del archivo: debe coincidir con la que publica el sitio.

```bash
sha256sum ubuntu.iso                           # Linux
```

```powershell
Get-FileHash .\windows.iso -Algorithm SHA256   # Windows (PowerShell)
```

3. **Grabar** el USB. Se borra todo lo que tenga.

| Herramienta | Para qué conviene |
|---|---|
| Rufus | Desde Windows, para casi cualquier ISO |
| balenaEtcher | La opción más simple para Linux |
| Ventoy | Tener varias ISO en un mismo USB |
| Media Creation Tool | Crear el instalador oficial de Windows |

En Linux también existe el comando `dd`, pero si se elige mal el destino borra otro disco sin preguntar. Para empezar, usar las herramientas gráficas.

## 5. Instalar

### Antes

1. Hacer una copia de seguridad.
2. Comprobar requisitos (RAM, disco, arquitectura).
3. Si el disco está cifrado con BitLocker, guardar la clave de recuperación.

### Durante

1. Conectar el USB y encender.
2. Pulsar la tecla del menú de arranque (suele ser F8, F9, F11 o F12, según el fabricante) y elegir el USB, preferentemente en modo UEFI.
3. Elegir idioma y teclado.
4. Elegir el disco y el particionado. El modo automático sirve para empezar. **"Usar todo el disco" borra lo que había.**
5. Crear usuario y contraseña.
6. Esperar, reiniciar y retirar el USB.

### Particiones habituales en un servidor Linux

En Linux las carpetas cuelgan de una raíz llamada `/`. Una carpeta puede estar en su propia partición.

| Partición | Para qué |
|---|---|
| ESP (`/boot/efi`) | Gestor de arranque |
| `/boot` | Kernel e initramfs |
| `/` | El sistema |
| `/var` | Datos que crecen: registros, bases de datos |
| swap | Espacio de disco que se usa cuando falta RAM |

Separar `/var` evita que los registros llenen la partición del sistema.

### Después

Actualizar, revisar red y hora, activar el firewall y anotar lo que se hizo.

## 6. Cuando no arranca

Primero identificar el paso de la tabla de la sección 2.

| Síntoma | Qué significa | Qué probar primero |
|---|---|---|
| No enciende nada | No hay energía | Cable, enchufe, fuente |
| Enciende sin imagen | El POST no termina o falla el video | Monitor y cable; reasentar la RAM |
| "No bootable device" | El firmware no encontró un sistema | Quitar USB, revisar orden de arranque y que se detecte el disco |
| `grub rescue>` | GRUB no encuentra sus archivos | Revisar cambios recientes en particiones; reinstalar GRUB desde un USB Live |
| *Kernel panic* | El kernel no pudo continuar | Elegir un kernel anterior en el menú de GRUB |
| Modo de emergencia | Falló el montaje de alguna partición | Leer `journalctl -xb` y revisar `/etc/fstab`, la lista de qué se monta al arrancar |
| Pantalla azul en Windows | Error grave, a menudo un driver | Anotar el código y usar el entorno de recuperación |

## 7. Práctica sin riesgo

Una **máquina virtual** es una computadora simulada dentro de la real. Se puede romper y borrar sin afectar al equipo.

1. Instalar VirtualBox.
2. Descargar una ISO de Ubuntu Server y verificar su hash.
3. Crear una máquina virtual e instalar. Aquí la ISO se carga directamente, sin USB.
4. Identificar en el arranque el firmware, GRUB, el kernel y el login.
5. Ejecutar `lsblk -f` para ver las particiones.
6. Ejecutar `systemd-analyze blame` para ver qué servicios demoran el arranque.

**Entregable:** explicar con palabras propias los ocho pasos del arranque y señalar cuáles se pudieron observar.

## Para saber más

Secure Boot cambió de certificados en 2026. Antes de administrar equipos con esta función, leer la [guía de Microsoft](https://support.microsoft.com/kb/5062710).

---

**Navegación:** [← 06 · Sistemas operativos](./06-sistemas-operativos.md) · [Índice del módulo](./README.md) · [08 · ITSM, ITIL y Gestión de Tickets →](./08-itsm-itil-y-tickets.md)
