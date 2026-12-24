# Glosario (canónico)

Glosario de referencia del curso (fuente única). Definiciones cortas, en lenguaje simple, para que un alumno pueda seguir el material en el orden de `guide.md`.

- Antes de commitear archivos nuevos o modificados, revisar si aparece un término nuevo o ambiguo y actualizar este glosario si hace falta.
- En los documentos, al primer uso difícil: aclaración breve + enlace a este glosario (sin copiar definiciones largas).

## Términos

| Término | Definición simple | Ejemplo / nota | Ver también |
|---|---|---|---|
| SysAdmin (Administrador de sistemas) | Persona que instala, configura y mantiene sistemas, servidores y servicios para que funcionen bien. | Administra usuarios, redes, backups y servicios. | servicio, runbook |
| SO (Sistema Operativo) | Software base que controla el hardware y permite usar programas. | Linux, Windows. | kernel, driver |
| Kernel | Núcleo del sistema operativo; habla directamente con el hardware. | Linux kernel. | SO, driver |
| Driver (controlador) | Programa que permite al SO usar un dispositivo de hardware. | Driver de audio o de red. | kernel, dispositivo |
| Hardware | Partes físicas de la computadora. | CPU, RAM, disco, placa de red. | SO |
| Shell | Programa donde escribís comandos para operar el sistema. | Bash, PowerShell. | terminal, CLI |
| Terminal | Ventana/programa que te da acceso a una shell. | Consola en Linux. | shell |
| CLI | Interfaz por texto basada en comandos. | `ls`, `ip a`, `amixer`. | terminal |
| Permisos | Reglas que indican quién puede leer, escribir o ejecutar algo. | `rwx` en Linux. | root, sudo |
| Root | Usuario administrador con permisos totales en Linux. | `sudo` ejecuta como root. | permisos, sudo |
| `sudo` | Comando para ejecutar una acción con permisos de administrador. | `sudo apt install ...` | root |
| Servicio (daemon/demonio) | Programa que corre en segundo plano para dar una función. | `sshd`, `pulseaudio.service`. | systemd |
| systemd | Sistema que arranca y administra servicios en muchas distros Linux. | `systemctl status ...` | servicio, journalctl |
| `systemctl` | Comando para controlar servicios de systemd. | `systemctl --user restart pulseaudio.service`. | systemd |
| `journalctl` | Comando para ver registros (logs) de systemd. | Diagnóstico de fallas de un servicio. | log, systemd |
| Log (registro) | Texto donde un sistema o programa anota eventos y errores. | `/var/log/...` o journal. | incidente, diagnóstico |
| Proceso | Programa en ejecución. | Un navegador o un servicio activo. | servicio |
| Dispositivo | Componente de hardware visto por el sistema. | Tarjeta de sonido, disco, USB. | driver |
| Tarjeta (card, audio) | Dispositivo de sonido detectado por el sistema. | `card 0`, `card 1`. | ALSA, sink |
| ALSA | Capa de audio de Linux que maneja el hardware de sonido a bajo nivel. | `amixer`, `alsactl`. | PulseAudio, card |
| PulseAudio | Servidor de sonido que mezcla y enruta audio entre apps y el hardware. | Usa ALSA por debajo. | sink, perfil (audio) |
| Sink (salida de audio) | Salida por donde PulseAudio envía el sonido. | `alsa_output...analog-stereo`. | PulseAudio, perfil (audio) |
| Perfil (audio) | Modo activo de una tarjeta (qué entradas/salidas usa). | Perfil `off` = no crea sinks. | card, sink |
| Puerto (audio) | Conector/salida específica de una tarjeta de audio. | `analog-output-lineout`. | sink |
| `amixer` | Comando de ALSA para ver/cambiar volumen y mute de canales. | `amixer -c 0 sset Master 100% unmute`. | ALSA, card |
| `alsactl` | Comando para guardar/restaurar el estado de ALSA. | `sudo alsactl store`. | ALSA |
| `pactl` | Comando para controlar PulseAudio (sinks, tarjetas, perfiles). | `pactl list sinks short`. | PulseAudio |
| Mute (silenciado) | Estado en que un canal/salida está apagado aunque haya volumen. | `unmute` = quitar silencio. | amixer |
| IP | Dirección numérica que identifica un equipo en una red. | `192.168.1.10`, `100.x.y.z` (Tailscale). | DNS, red |
| DNS | Sistema que traduce nombres a direcciones IP. | `ejemplo.local` → IP. | IP |
| Puerto (red) | Número que identifica un servicio dentro de un equipo. | 22 SSH, 80 HTTP, 443 HTTPS. | TCP/UDP, firewall |
| TCP/UDP | Protocolos de transporte de red; TCP confirma entrega, UDP es más liviano. | HTTP usa TCP. | puerto (red) |
| HTTP/HTTPS | Protocolo web; HTTPS es la versión cifrada. | Códigos 200/404/500. | puerto (red) |
| SSH | Acceso remoto seguro por consola a otro equipo. | `ssh usuario@host`. | clave SSH, puerto (red) |
| Clave SSH | Par de claves para autenticarse sin contraseña (más seguro). | `ed25519`. | SSH |
| Firewall | Filtro que permite o bloquea tráfico de red según reglas. | `ufw`, firewall de Windows. | puerto (red) |
| NAT | Traducción de direcciones de red; suele ocultar IPs privadas detrás de una pública. | Router doméstico. | Tailscale |
| Tailscale | Red privada (VPN overlay) que conecta equipos de forma simple y segura. | Acceso por IP `100.x` / MagicDNS. | NAT, SSH, RDP |
| MagicDNS | Resolución automática de nombres dentro de una red Tailscale (*tailnet*). | `nombre.tailXXXX.ts.net` en lugar de la IP `100.x`. | Tailscale, DNS |
| RDP | Protocolo para ver y controlar el escritorio de otro equipo por red. | Usa el puerto TCP 3389; en Windows se abre con `mstsc`. | puerto (red), xrdp, FreeRDP |
| xrdp | Servidor RDP en Linux: recibe conexiones hacia el escritorio Linux. | `sudo systemctl enable --now xrdp`. | RDP, FreeRDP |
| FreeRDP (`xfreerdp3`) | Cliente RDP en Linux: inicia conexiones hacia Windows o hacia `xrdp`. | `xfreerdp3 /u:usuario /v:IP` (Debian 13; en Debian 12 era `xfreerdp`). | RDP, xrdp |
| `mstsc` | Cliente de «Conexión a Escritorio remoto» incluido en Windows. | Se abre escribiendo `mstsc` en Ejecutar o PowerShell. | RDP |
| TermService | Servicio de Windows que gestiona las sesiones de Escritorio remoto (RDP). | Si queda colgado, no levanta el listener `rdp-tcp`. | RDP, SessionEnv, UmRdpService |
| SessionEnv | Servicio dependiente de RDP que aplica la configuración del entorno de sesión en Windows. | Debe estar iniciado para que funcione RDP. | TermService |
| UmRdpService | Servicio dependiente de RDP para redirección de dispositivos locales en la sesión remota. | Debe estar iniciado junto con `SessionEnv`. | TermService |
| `rdp-tcp` | Nombre del listener de RDP en Windows; escucha en TCP `3389`. | `qwinsta` muestra `rdp-tcp` en estado `Listen`. | RDP, TermService |
| TLS (*Transport Layer Security*) | Protocolo de cifrado usado por RDP (`SecurityLayer = 2`); requiere certificado con clave privada. | En Windows usa el almacén `Remote Desktop` y `TSSecKeySet1`. | RDP, NLA |
| NLA (*Network Level Authentication*) | Autenticación del usuario antes de abrir la sesión gráfica RDP (`UserAuthentication = 1`). | Desactivarla temporalmente para diagnosticar debilita la seguridad. | RDP, TLS |
| `certutil` | Comando de Windows para consultar y gestionar el almacén de certificados. | `certutil -store "Remote Desktop"`. | TLS, RDP |
| `qwinsta` | Comando de Windows que muestra sesiones y listeners RDP. | `qwinsta` → `rdp-tcp` en `Listen`. | `rdp-tcp` |
| Backup (respaldo) | Copia de datos para poder recuperarlos ante fallos o borrados. | Regla 3-2-1. | restore |
| Restore (restauración) | Recuperar datos desde un backup. | Probar el restore valida el backup. | backup |
| Runbook | Procedimiento paso a paso para resolver una falla o tarea operativa conocida. | `RB-002` audio. | SOP, incidente |
| SOP | Procedimiento estándar planificado (rutina), con criterios de cierre. | Backup previo a mantenimiento. | runbook |
| Incidente (INC) | Interrupción o degradación no planificada de un servicio. | Sin audio tras reinicio. | ticket, SLA |
| Ticket | Registro de un pedido o problema para darle seguimiento. | `INC-012`. | incidente, SLA |
| SLA | Acuerdo/objetivo de tiempos de respuesta y resolución. | Responder P1 en 15 min. | ticket, incidente |
| Post-mortem / RCA | Análisis después del incidente para entender la causa raíz y prevenir repetición. | Documento en `ops/incidents/`. | incidente, runbook |
| ITSM | Forma de organizar y gestionar servicios de TI (procesos, tickets, cambios). | ITIL/GLPI. | ticket, SLA |
| GLPI | Herramienta web open source para tickets e inventario IT. | Mesa de ayuda + CMDB. | ITSM, ticket |
| Docker | Plataforma para ejecutar aplicaciones en contenedores aislados. | Docker Engine + Compose. | contenedor, imagen |
| Contenedor | Entorno aislado que empaqueta una app y sus dependencias. | Más liviano que una VM. | Docker, VM |
| Imagen (contenedor) | Plantilla de solo lectura desde la que se crea un contenedor. | `mariadb:10.11`. | Docker |
| Máquina virtual (VM) | Computadora simulada por software con su propio SO. | Más pesada que contenedor. | contenedor |
| SMB/CIFS | Protocolo para compartir archivos/carpetas en red (Windows/Samba). | Unidad de red mapeada. | Samba, punto de montaje |
| Samba | Servicio Linux que comparte archivos/impresoras usando SMB/CIFS. | Share para Windows. | SMB/CIFS |
| Punto de montaje | Carpeta local donde se "conecta" un disco o recurso remoto para poder usarlo. | `/media/samba-shared`. | fstab, SMB/CIFS |
| fstab | Archivo de Linux (`/etc/fstab`) que define qué discos/recursos se montan y cómo. | Montaje persistente de un share SMB. | punto de montaje, automount |
| Automount | Montaje automático que se realiza al acceder al punto de montaje (no necesariamente al arrancar). | `x-systemd.automount` en fstab. | fstab, punto de montaje |
| Input Leap | Software KVM (teclado/video/mouse) por red para controlar varios equipos con un solo teclado y mouse; fork de Barrier. | Servidor (`input-leaps`) comparte; cliente (`input-leapc`) se conecta. | KVM (software), systemd |
| KVM (software) | Aquí: compartir teclado y mouse entre equipos por red (no es virtualización KVM del kernel). | Input Leap/Barrier. | Input Leap |
| Zabbix | Herramienta de monitoreo para métricas y alertas de infraestructura. | Alerta por CPU/disco/servicio caído. | monitoreo |
| Ansible | Herramienta para automatizar configuración de servidores por SSH. | Playbooks YAML idempotentes. | automatización, SSH |
| CPU (procesador) | Componente que ejecuta instrucciones de programas y coordina el sistema. | Intel/AMD; núcleos e hilos. | RAM, chipset |
| Chipset | Circuito de la placa madre que gestiona periféricos y compatibilidad (USB, SATA, PCIe del chipset, etc.). | PCH en Intel. | CPU, placa madre |
| Placa madre (motherboard) | Placa principal que conecta y alimenta los componentes de la computadora. | ATX/mATX/ITX. | CPU, chipset, VRM |
| VRM | Módulo regulador de voltaje; convierte 12 V en el voltaje bajo y estable que necesita la CPU u otros chips. | Fases de alimentación. | PSU, CPU |
| MOSFET | Transistor que actúa como interruptor rápido; en un VRM conmuta la energía. | Parte de las fases del VRM. | VRM |
| PSU (fuente de alimentación) | Convierte corriente alterna de la pared en corriente continua para el equipo. | ATX 650 W 80 PLUS. | VRM |
| PCIe | Bus de conexión de alta velocidad por carriles (*lanes*) para expansión y almacenamiento. | GPU x16, NVMe x4. | NIC, GPU, SSD |
| BIOS/UEFI | Firmware de la placa madre que inicializa el hardware y arranca el sistema. | Configurar boot order / Secure Boot. | POST, firmware |
| POST | Autoprueba de encendido; chequeo inicial de hardware al arrancar. | Beeps/LEDs de error. | BIOS/UEFI |
| RAM | Memoria temporal de trabajo; pierde datos al apagar. | DDR4/DDR5. | almacenamiento, swap |
| ECC | Memoria que detecta y corrige algunos errores de bits. | Común en servidores. | RAM, servidor |
| DIMM / SO-DIMM | Formatos físicos de módulos de RAM (escritorio/portátil). | SO-DIMM en notebooks. | RAM |
| DDR | Tipo de RAM de doble tasa de datos; generaciones no compatibles entre sí. | DDR4 ≠ DDR5. | RAM |
| XMP/EXPO | Perfiles que aplican la velocidad/latencias configuradas del módulo de RAM. | Se activan en BIOS/UEFI. | RAM, BIOS/UEFI |
| Swap (memoria virtual) | Espacio en disco usado como extensión de RAM cuando falta memoria. | Lento comparado con RAM. | RAM |
| Almacenamiento | Medio persistente donde se guardan SO y datos. | HDD, SSD, NVMe. | RAM, backup |
| HDD | Disco mecánico con platos; barato y más lento. | Bueno para backups masivos. | almacenamiento |
| SSD | Almacenamiento sólido sin partes móviles. | SATA o NVMe. | almacenamiento, NVMe |
| NVMe | Protocolo de almacenamiento rápido sobre PCIe. | M.2 NVMe. | SSD, PCIe |
| M.2 | Formato físico de tarjeta para SSDs (puede ser SATA o NVMe). | M.2 2280. | SSD, NVMe |
| SATA | Interfaz/protocolo común para discos y SSDs 2,5"/3,5". | SSD SATA 2,5". | HDD, SSD |
| SMART | Datos de autodiagnóstico del disco (salud, errores, desgaste). | `smartctl`. | HDD, SSD |
| RAID | Combina varios discos para rendimiento y/o tolerancia a fallos. | RAID 1 espejo, RAID 5 paridad. | backup, HBA |
| HBA | Adaptador que conecta discos al sistema/controladora (a menudo en modo passthrough). | Usado con ZFS/RAID por software. | RAID, servidor |
| Hot-swap | Reemplazo de un componente (disco/fuente) con el equipo encendido. | Bahías frontales de servidor. | servidor, RAID |
| Servidor | Computadora diseñada para dar servicios a otros equipos de forma continua. | Servidor rack 24/7. | rack, BMC |
| Rack | Bastidor estandarizado para montar equipos de TI. | Rack 19", 42U. | U, PDU |
| U (unidad de rack) | Unidad de altura en un rack: 1U = 1,75 pulgadas (44,45 mm). | Servidor 2U. | rack |
| BMC / IPMI | Controlador de gestión remota del servidor (encendido, consola, sensores) independiente del SO. | iDRAC/iLO. | servidor |
| PDU | Regleta de distribución eléctrica para rack. | PDU A+B. | UPS, rack |
| UPS | Batería/energía de respaldo ante cortes eléctricos. | Apagado ordenado. | PDU |
| GPU | Procesador gráfico; también usado para cómputo paralelo. | Integrada o dedicada. | VRM, PCIe |
| NIC (adaptador de red) | Tarjeta/interfaz que conecta un equipo a la red. | Ethernet 1 GbE, SFP+. | switch, router |
| Switch | Equipo que conecta dispositivos dentro de una misma red local (LAN). | Switch ToR en rack. | NIC, VLAN |
| Router | Equipo que conecta redes distintas y enruta tráfico entre ellas. | Borde LAN/Internet. | switch, firewall |
| Access Point (AP) | Punto de acceso que brinda Wi-Fi a una red cableada. | AP en oficina. | switch |
| Patch panel | Panel donde termina el cableado estructurado para conectarlo ordenadamente al switch. | Parcheo en rack. | switch, rack |
| RJ45 | Conector típico de cable de red de par trenzado. | Cable Cat6 con RJ45. | NIC, switch |
| SFP/SFP+ | Puerto/módulo para fibra o DAC en equipos de red/servidores. | Enlace 10G DAC. | NIC, switch |
| PoE | Alimentación eléctrica entregada por el cable de red Ethernet. | AP alimentado por switch. | switch, AP |
| tar | Herramienta para agrupar archivos/directorios en un solo archivo (.tar/tarball); suele combinarse con compresión. | `tar -czvf backup.tar.gz carpeta/`. | backup, compresión |
| Tarball | Archivo resultante de `tar` (agrupa muchos archivos en uno), comprimido o no. | `proyecto.tar.gz`. | tar, compresión |
| Compresión | Reducir tamaño de datos con un algoritmo (gzip, xz, zstd, etc.). | `.tar.gz` = tar + gzip. | tar, backup |
