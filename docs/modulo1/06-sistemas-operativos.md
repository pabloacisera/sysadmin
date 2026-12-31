# Sistemas operativos

Las lecciones de hardware ([electrónica y electricidad](./02-electronica-y-electricidad.md), [hardware de PC](./03-hardware-pc.md), [red física](./04-redes-fisicas.md) y [servidores](./05-servidores.md)) explicaron las piezas físicas. Esta explica el software que las administra: el **sistema operativo (SO)**.

Continúa en [Instalación y arranque](./07-instalacion-y-arranque.md), la parte práctica.

## Metadatos
* **Módulo:** 1 (Fundamentos, hardware, sistemas y operación)
* **Lección:** 06 de 09
* **Relacionados:** [Glosario](../glosario.md#términos), [03 · Hardware de PC](./03-hardware-pc.md), [05 · Servidores](./05-servidores.md), siguiente [07 · Instalación y arranque](./07-instalacion-y-arranque.md)

> **Navegación del módulo:** ← [05 · Servidores](./05-servidores.md) · [Índice del módulo](./README.md) · [07 · Instalación y arranque](./07-instalacion-y-arranque.md) →

## Mapa rápido

| Bloque | Qué responde |
|---|---|
| Qué es y cómo se compone | Para qué existe un SO |
| Funciones y características | Qué hace y cómo compararlo |
| Procesos y servicios | Qué se está ejecutando y cómo se administra |
| Tipos | Qué clases de SO hay |
| Entorno empresarial y nube | Qué se usa y por qué |
| Operación | Qué debe saber hacer un SysAdmin |

## Qué es un sistema operativo

Es el conjunto de programas que **administra el hardware** y ofrece **servicios a las aplicaciones**. Sin él, cada programa tendría que saber manejar el disco, la red, el teclado y la memoria por su cuenta.

```text
Usuario
  ↓
Aplicaciones (navegador, base de datos, servidor web)
  ↓
Shell / interfaz gráfica / bibliotecas
  ↓  llamadas al sistema (syscalls)
Kernel
  ↓  drivers
Hardware (CPU, RAM, discos, red)
```

### Componentes

| Componente | Función | Ejemplo |
|---|---|---|
| Kernel (núcleo) | Controla CPU, memoria, dispositivos y seguridad | Linux, Windows NT, XNU |
| Drivers | Traducen órdenes del kernel a un dispositivo concreto | Driver de NIC o GPU |
| Bibliotecas | Funciones comunes para programas | glibc, musl, Win32 API |
| Shell | Interpreta comandos | bash, zsh, PowerShell |
| Interfaz gráfica | Ventanas y escritorio | GNOME, KDE, Explorer |
| Servicios / daemons | Procesos en segundo plano | sshd, cron, Windows Update |
| Utilidades | Administración diaria | ip, systemctl, Task Manager |

**Linux es un kernel.** Ubuntu, Debian o RHEL son **distribuciones**: kernel + herramientas + gestor de paquetes + política de soporte.

### Modo kernel y modo usuario

La CPU ofrece niveles de privilegio:

- **Modo kernel:** acceso total al hardware. Un fallo aquí puede tumbar el sistema (*kernel panic*, pantallazo azul).
- **Modo usuario:** acceso restringido. Si un programa falla, normalmente muere solo ese proceso.

Para pedir algo privilegiado (abrir un archivo, enviar un paquete), el programa hace una **llamada al sistema**. En Linux se pueden observar con `strace`.

### Tipos de kernel

| Diseño | Idea | Ventaja / costo | Ejemplo |
|---|---|---|---|
| Monolítico (modular) | Casi todo corre en modo kernel | Rápido; un driver defectuoso afecta todo | Linux, FreeBSD |
| Microkernel | Solo lo mínimo en modo kernel | Aislamiento; más comunicación interna | MINIX, QNX, seL4 |
| Híbrido | Mezcla de ambos | Compromiso práctico | Windows NT, XNU (macOS) |

## Funciones

| Función | Qué hace | Qué mira un SysAdmin |
|---|---|---|
| Procesos | Crea, planifica y finaliza programas | Uso de CPU, carga, procesos colgados |
| Memoria | Asigna RAM, memoria virtual, swap | Consumo, swapping, OOM killer |
| Archivos | Organiza datos en sistemas de archivos | Espacio, inodos, integridad |
| Dispositivos (E/S) | Gestiona hardware mediante drivers | Detección y errores |
| Red | Implementa TCP/IP, sockets, filtrado | IP, rutas, DNS, puertos |
| Seguridad | Usuarios, permisos, aislamiento | Accesos, parches, auditoría |
| Interfaz | CLI, GUI y APIs | Administración local y remota |

## Procesos y servicios

Es lo que un SysAdmin mira todos los días: qué se está ejecutando y si lo que debe estar funcionando realmente funciona.

### Programa y proceso

- **Programa:** un archivo con instrucciones, guardado en el disco. Por sí solo no hace nada.
- **Proceso:** ese programa **en ejecución**, cargado en RAM y usando recursos.

Es como una receta y la preparación de esa receta: la receta está escrita en el libro; cocinarla es una actividad que ocupa tiempo e ingredientes. Con una misma receta se pueden preparar varias comidas a la vez, así como de un mismo programa pueden existir varios procesos.

### Qué tiene un proceso

| Dato | Qué es |
|---|---|
| PID | Número que identifica al proceso |
| PPID | PID del proceso que lo creó (su padre) |
| Usuario | Con qué permisos actúa |
| Memoria | RAM que tiene asignada |
| CPU | Tiempo de procesador que consume |
| Estado | Qué está haciendo ahora |

Un proceso crea a otros (**hijos**). Al abrir una terminal y escribir un comando, la shell crea un proceso para ejecutarlo. En Linux, el primero es el **PID 1** (normalmente `systemd`).

Un proceso tiene uno o más **hilos** (*threads*): tareas que avanzan dentro de él y comparten su memoria.

### Estados (Linux)

Hay muchos más procesos que núcleos, así que el sistema operativo los turna muy rápido. El **planificador** (*scheduler*) decide a quién le toca.

| Estado | Letra | Significado |
|---|---|---|
| Ejecutando o listo | R | Usa la CPU o espera su turno |
| Durmiendo | S | Espera algo (un clic, una petición de red) |
| Espera ininterrumpible | D | Suele esperar al disco |
| Detenido | T | Pausado |
| Zombi | Z | Terminó, pero su padre aún no recogió el resultado |

Que la mayoría esté durmiendo es normal.

### Ver y terminar procesos

```bash
ps aux              # lista todos los procesos
top                 # vista en vivo (salir con q)
kill 1234           # pide al proceso 1234 que termine (SIGTERM)
kill -9 1234        # lo mata a la fuerza (SIGKILL)
```

`kill` envía una **señal**, un aviso al proceso. Probar primero sin `-9`, porque así el programa puede guardar y cerrar bien. En Windows: Administrador de tareas, `Get-Process` y `Stop-Process`.

### Qué es un servicio

Un **servicio** es una función que el sistema mantiene disponible en segundo plano, sin que nadie tenga que abrirla: un servidor web, una base de datos, el acceso remoto. En Linux, el programa que corre así se llama **daemon** (por eso `sshd`, `mysqld`).

El **gestor de servicios** (`systemd` en la mayoría de las distribuciones Linux, *Service Control Manager* en Windows) los inicia al arrancar, los detiene, puede reiniciarlos si fallan y guarda o centraliza sus registros.

### Similitudes y diferencias

**La similitud:** cuando un servicio está trabajando, lo hace mediante uno o más procesos. Tienen PID, consumen CPU y RAM y actúan con los permisos de un usuario.

**La diferencia:** el proceso es la ejecución concreta; el servicio es la configuración que dice qué ejecutar, cuándo, con qué usuario y qué hacer si falla.

| Aspecto | Proceso | Servicio |
|---|---|---|
| Qué es | Un programa ejecutándose | Una función administrada por el sistema |
| Quién lo inicia | Un usuario u otro proceso | El gestor de servicios |
| Interacción | Puede tener ventana o terminal | Normalmente ninguna |
| Si se cierra la sesión | Los del usuario suelen terminar | Sigue funcionando |
| Si falla | Queda terminado | Puede reiniciarse solo, si está configurado |
| Cómo se identifica | Por PID, que cambia en cada ejecución | Por nombre, que se mantiene |

No siempre es uno a uno:

- Un servicio puede tener **varios procesos**: `nginx` usa uno principal y varios de trabajo.
- En Windows, un proceso `svchost.exe` puede alojar **varios servicios**.
- Algunos servicios ejecutan una tarea, terminan y no dejan procesos.
- Todo servicio en marcha usa procesos, pero **no todo proceso es un servicio**: el bloc de notas no lo es.

### Administrar servicios

```bash
systemctl status nginx     # ¿está funcionando?
sudo systemctl start nginx     # iniciarlo ahora
sudo systemctl stop nginx      # detenerlo ahora
sudo systemctl restart nginx   # detenerlo e iniciarlo
sudo systemctl enable nginx    # iniciarlo en cada arranque
sudo systemctl disable nginx   # no iniciarlo en el arranque
journalctl -u nginx        # leer sus registros
```

`start` y `enable` no son lo mismo: `start` actúa **ahora**; `enable`, **en los próximos arranques**. Para ambas cosas: `systemctl enable --now nginx`. En Windows: `Get-Service`, `Start-Service`, `Set-Service -StartupType Automatic`.

### Ejemplo: "la página web no carga"

1. `systemctl status nginx`: ¿el servicio está activo?
2. `journalctl -u nginx`: si falló, ¿qué error dejó?
3. `ss -tulpn`: ¿hay un proceso escuchando en el puerto 80 o 443?
4. `top`: ¿falta CPU o memoria?

## Características para comparar sistemas

| Característica | Significado |
|---|---|
| Multitarea | Varios procesos avanzan a la vez |
| Multiusuario | Varios usuarios con permisos separados |
| Multiprocesamiento | Aprovecha varios núcleos o CPU |
| Concurrencia | Coordina tareas que compiten por recursos |
| Estabilidad | Tolera errores sin caerse |
| Seguridad | Controla quién puede hacer qué |
| Escalabilidad | Funciona con más carga o hardware |
| Portabilidad | Corre en distintas arquitecturas |
| Compatibilidad | Ejecuta el software y hardware necesario |

## Tipos de sistemas operativos

### Según su uso

| Tipo | Para qué | Ejemplos |
|---|---|---|
| Escritorio | Uso interactivo | Windows 11, macOS, Ubuntu Desktop, Fedora |
| Servidor | Servicios 24/7 | Windows Server, RHEL, Debian, Ubuntu Server |
| Móvil | Teléfonos y tablets | Android, iOS |
| Embebido | Función específica en un dispositivo | OpenWrt, Yocto Linux |
| Tiempo real (RTOS) | Respuesta en plazos garantizados | FreeRTOS, Zephyr, QNX, VxWorks |
| Mainframe | Transacciones masivas y críticas | IBM z/OS |
| Hipervisor | Ejecutar máquinas virtuales | ESXi, Hyper-V, Proxmox VE (Debian + KVM) |
| Para contenedores | SO mínimo para correr contenedores | Flatcar, Talos, Bottlerocket |

Un Arduino Uno clásico **no usa sistema operativo**: ejecuta directamente un único programa (*bare metal*). Algunas placas más potentes pueden usar un RTOS.

### Según cómo trabajan

- **Monotarea / multitarea**
- **Monousuario / multiusuario**
- **Por lotes (batch):** procesa trabajos sin interacción.
- **Tiempo compartido:** reparte la CPU entre usuarios y procesos.
- **Distribuido:** varias máquinas se presentan como un solo sistema.

### Familias

| Familia | Incluye | Nota |
|---|---|---|
| Windows NT | Windows de escritorio y Server | Fuerte en entornos con Active Directory |
| Linux | Debian, Ubuntu, RHEL, SUSE, Alpine, Android | Código abierto |
| BSD | FreeBSD, OpenBSD, NetBSD | Frecuente en redes y appliances |
| Unix comerciales | AIX, Solaris, HP-UX | Sistemas heredados y cargas críticas |
| Apple | macOS, iOS | Base Darwin (XNU) |

## Predominio en la empresa y en la nube

No hay un único ganador: depende del lugar.

| Ámbito | Predomina | Motivo |
|---|---|---|
| Puestos de trabajo | Windows | Aplicaciones de oficina, gestión centralizada |
| Identidad corporativa | Windows Server (Active Directory) | Integración con el ecosistema Microsoft |
| Servidores web | Linux | Costo, automatización, estabilidad |
| Nube y contenedores | Linux | Docker y Kubernetes nacieron sobre Linux |
| Supercomputación | Linux | Los 500 equipos del TOP500 lo usan |
| Móviles | Android e iOS | Ecosistema de consumo |
| Redes y appliances | Linux, BSD y SO propietarios | Depende del fabricante |

**Cuidado con los porcentajes.** Las "cuotas de mercado de servidores" cambian mucho según se midan ventas, sitios web visibles o máquinas virtuales. Antes de citar una cifra, revisar qué se midió.

### Distribuciones habituales en servidor

| Familia | Distribuciones | Paquetes | Perfil |
|---|---|---|---|
| Debian | Debian, Ubuntu Server | `apt`, `.deb` | Nube, web, desarrollo |
| Red Hat | RHEL, Rocky, AlmaLinux | `dnf`, `.rpm` | Empresa con soporte y certificaciones |
| SUSE | SLES, openSUSE Leap | `zypper`, `.rpm` | Empresa, entornos SAP |
| Alpine | Alpine | `apk` | Imágenes de contenedor pequeñas |

### Ciclo de vida

Un SO sin soporte deja de recibir parches de seguridad. Estado a diciembre de 2026:

| Sistema | Referencia |
|---|---|
| Ubuntu 26.04 LTS | Soporte estándar hasta 2031; ampliado con Ubuntu Pro hasta 2036 |
| Debian 13 (trixie) | Soporte regular hasta 2028; LTS hasta 2030 |
| Windows Server 2025 | Soporte principal hasta noviembre de 2029 |
| Windows Server 2022 | Soporte principal terminado en octubre de 2026; quedan parches de soporte extendido |
| Windows 10 | Soporte general terminado en octubre de 2025; solo actualizaciones ESU |

**Criterio de SysAdmin:** en producción usar versiones LTS o empresariales, y planificar la migración antes del fin de soporte.

### Licencias

- **Software libre / código abierto:** se puede usar, estudiar, modificar y redistribuir según su licencia (GPL, MIT, BSD). Libre no siempre significa soporte gratis.
- **Propietario:** uso sujeto a contrato. Windows Server, por ejemplo, licencia por núcleos y puede requerir CAL (licencias de acceso de cliente).
- **Suscripción:** RHEL o SLES cobran principalmente soporte y actualizaciones.

### Modelos de nube

| Modelo | Quién administra el SO |
|---|---|
| On-premise | La organización |
| IaaS (máquina virtual) | El cliente; el proveedor administra el hardware |
| PaaS | El proveedor |
| SaaS | El proveedor |

### Máquinas virtuales y contenedores

| Aspecto | Máquina virtual | Contenedor |
|---|---|---|
| Kernel | Propio | Comparte el del host |
| Arranque | Completo, como una PC | Inicia un proceso |
| Tamaño | Gigabytes | Megabytes a gigabytes |
| Aislamiento | Mayor | Menor |

- **Hipervisor tipo 1:** corre sobre el hardware (ESXi, Hyper-V, Xen).
- **Hipervisor tipo 2:** corre sobre otro SO (VirtualBox, VMware Workstation).
- **KVM:** módulo del kernel que convierte a Linux en hipervisor.

## Lo que un SysAdmin debe saber operar

### Sistemas de archivos

| Sistema | Uso típico |
|---|---|
| ext4 | Linux, opción general |
| XFS | Servidores, archivos grandes (por defecto en RHEL) |
| Btrfs | Snapshots (SUSE, Fedora) |
| ZFS | Integridad, snapshots, almacenamiento |
| NTFS | Windows |
| ReFS | Windows Server, datos |
| FAT32 / exFAT | USB y partición EFI (FAT32) |

Rutas clave en Linux: `/etc` (configuración), `/var/log` (registros), `/home` (usuarios), `/boot` (arranque), `/tmp` (temporales), `/proc` y `/sys` (información del kernel).

### Usuarios y permisos

- `root` (Linux) y `Administrator` (Windows) tienen control amplio.
- Trabajar con usuario común y elevar solo cuando haga falta (`sudo`, UAC).
- Permisos Linux: lectura (4), escritura (2), ejecución (1) para dueño, grupo y otros. `chmod 640` = dueño lee y escribe, grupo lee.
- **Mínimo privilegio:** dar solo el acceso necesario.

### Comandos básicos

| Tarea | Linux (systemd) | Windows (PowerShell) |
|---|---|---|
| Versión del SO | `cat /etc/os-release`, `uname -r` | `Get-ComputerInfo` |
| Procesos | `ps aux`, `top` | `Get-Process` |
| Servicios | `systemctl status nginx` | `Get-Service` |
| Registros | `journalctl -u nginx` | `Get-WinEvent -LogName System -MaxEvents 50` |
| Disco | `df -h`, `lsblk` | `Get-Volume` |
| Memoria | `free -h` | Administrador de tareas |
| Red | `ip a`, `ss -tulpn` | `Get-NetIPAddress`, `Get-NetTCPConnection` |
| Actualizar | `apt update && apt upgrade` / `dnf upgrade` | Windows Update |

### Rutina de operación

- **Parches:** probar primero, aplicar en ventana de mantenimiento y tener vuelta atrás.
- **Backups 3-2-1:** tres copias, en dos medios distintos, una fuera del sitio. Un backup no probado no es confiable.
- **Snapshots:** útiles antes de un cambio; no reemplazan backups.
- **Acceso remoto:** SSH con claves; RDP nunca expuesto directo a Internet.
- **Firewall:** abrir solo los puertos necesarios.
- **Hora:** sincronizar con NTP; sin hora correcta fallan certificados, autenticación y análisis de logs.
- **Monitoreo:** CPU, RAM, disco, red, servicios.
- **Automatización:** bash, PowerShell, Python, Ansible.
- **Documentación:** inventario, runbooks y registro de cambios.

### Autoevaluación

1. ¿Qué diferencia hay entre kernel y distribución?
2. ¿Por qué un programa en modo usuario no accede directo al disco?
3. ¿Cuándo usarías una máquina virtual y cuándo un contenedor?
4. ¿Qué riesgo tiene un SO fuera de soporte?
5. ¿En qué se parecen y en qué se diferencian un proceso y un servicio?
6. ¿Qué diferencia hay entre `systemctl start` y `systemctl enable`?

### Fuentes para ampliar

- Tanenbaum y Bos, *Modern Operating Systems*.
- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) (gratuito).
- [TOP500](https://www.top500.org/)
- Ciclos de vida: [endoflife.date](https://endoflife.date/) y la página oficial de cada fabricante.

---

**Navegación:** [← 05 · Servidores](./05-servidores.md) · [Índice del módulo](./README.md) · [07 · Instalación y arranque →](./07-instalacion-y-arranque.md)
