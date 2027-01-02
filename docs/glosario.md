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
| HTTP/HTTPS | Protocolo web; HTTPS es la versión cifrada. | Códigos 200/404/500. | puerto (red), TLS, Nginx |
| Nginx | Servidor web y proxy inverso de código abierto; también hace balanceo de carga y termina TLS. | Servir estáticos o reenviar a una app en `127.0.0.1:8080`. | proxy inverso, server block, HTTP/HTTPS |
| Proxy inverso | Servidor intermediario que recibe peticiones de clientes y las reenvía a uno o más servicios internos; el cliente no habla directo con la app. | Nginx delante de `codium-server` en `127.0.0.1:8088`. | Nginx, HTTP/HTTPS |
| Server block (bloque de servidor) | Bloque de configuración de Nginx que define cómo atender un sitio (dominio/puerto/raíz/proxy); equivalente a un virtual host. | Archivo en `/etc/nginx/sites-available/mi-sitio`. | Nginx, proxy inverso |
| SSH | Acceso remoto seguro por consola a otro equipo. | `ssh usuario@host`. | clave SSH, puerto (red) |
| Clave SSH | Par de claves para autenticarse sin contraseña (más seguro). | `ed25519`. | SSH |
| Firewall | Filtro que permite o bloquea tráfico de red según reglas. | `ufw`, firewall de Windows. | puerto (red) |
| NAT | Traducción de direcciones de red: cambia la IP de origen/destino de los paquetes (normalmente para que redes privadas salgan a internet detrás de una IP pública). | Router doméstico; QEMU modo `user`; `lxcbr0`. | PAT, DNAT, masquerade, Tailscale |
| PAT | Traducción de direcciones de puertos (también *NAT de sobrecarga*): además de la IP cambia el puerto, permitiendo que muchos equipos compartan una sola IP pública. | Varios hosts saliendo por la misma IP del router. | NAT, masquerade |
| DNAT | NAT de destino: reescribe la IP/puerto de destino para redirigir una conexión entrante hacia otro equipo/puerto. | `iptables -t nat -A PREROUTING ... -j DNAT --to-destination 10.0.3.100:80`. | NAT, PAT |
| Masquerade (enmascaramiento) | Variante de NAT de origen (SNAT) donde la IP de salida se toma automáticamente de la interfaz; típico en bridges de contenedores/VMs. | `lxcbr0` dando salida a internet a contenedores. | NAT, PAT, bridge (puente de red) |
| Tailscale | Red privada (VPN overlay) que conecta equipos de forma simple y segura. | Acceso por IP `100.x` / MagicDNS. | NAT, SSH, RDP |
| MagicDNS | Resolución automática de nombres dentro de una red Tailscale (*tailnet*). | `nombre.tailXXXX.ts.net` en lugar de la IP `100.x`. | Tailscale, DNS |
| RDP | Protocolo para ver y controlar el escritorio de otro equipo por red. | Usa el puerto TCP 3389; en Windows se abre con `mstsc`. | puerto (red), xrdp, FreeRDP |
| xrdp | Servidor RDP en Linux: recibe conexiones hacia el escritorio Linux. | `sudo systemctl enable --now xrdp`. | RDP, FreeRDP |
| FreeRDP (`xfreerdp3`) | Cliente RDP en Linux: inicia conexiones hacia Windows o hacia `xrdp`. | `xfreerdp3 /u:usuario /v:IP` (Debian 13; en Debian 12 era `xfreerdp`). | RDP, xrdp |
| `mstsc` | Cliente de «Conexión a Escritorio remoto» incluido en Windows. | Se abre escribiendo `mstsc` en Ejecutar o PowerShell. | RDP |
| Visor de eventos (Event Viewer) | Consola de Windows para revisar registros del sistema y aplicaciones. | Útil para ver errores en la hora del fallo. | logs, Windows |
| Cola de impresión | Lista de trabajos pendientes que Windows envía a una impresora. | Si se traba, no salen impresiones nuevas. | Print Spooler |
| Print Spooler | Servicio de Windows que gestiona la cola de impresión. | Reiniciarlo puede destrabar impresiones. | cola de impresión |
| `ipconfig` | Comando de Windows para ver la configuración IP, DNS y gateway. | `ipconfig /all`. | DNS, DHCP |
| `nslookup` | Comando para consultar resolución DNS. | `nslookup dominio`. | DNS |
| `tracert` | Comando de Windows para ver la ruta de red hacia un destino. | Similar a `traceroute` en Linux. | ping, ruta |
| `Test-NetConnection` | Comando de PowerShell para probar conectividad y puertos TCP. | `Test-NetConnection host -Port 445`. | puerto (red), SMB/CIFS |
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
| Contenedor | Entorno aislado que empaqueta una app y sus dependencias, compartiendo el kernel del host. | Más liviano que una VM. | Docker, VM, Contenedor de sistema |
| Contenedor de sistema | Contenedor que se comporta como una "mini máquina Linux" (usuarios, procesos, red y servicios propios) pero **sin kernel propio**: comparte el kernel del host. | LXC: `lxc-create`/`lxc-start`. | Contenedor, LXC, namespace, cgroup |
| Imagen (contenedor) | Plantilla de solo lectura desde la que se crea un contenedor. | `mariadb:10.11`. | Docker, Contenedor |
| Máquina virtual (VM) | Computadora simulada por software con su propio SO y su propio kernel. | Más pesada que un contenedor. | Contenedor, hipervisor |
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
| VRM | Módulo regulador de voltaje; convierte 12 V en el voltaje bajo y estable que necesita la CPU u otros chips. | Fases de alimentación. | PSU, CPU, bobina (inductor), capacitor, PWM |
| MOSFET | Transistor que actúa como interruptor rápido; en un VRM conmuta la energía. | Parte de las fases del VRM. | VRM, transistor |
| PSU (fuente de alimentación) | Convierte corriente alterna de la pared en corriente continua para el equipo. | ATX 650 W 80 PLUS. | VRM, corriente alterna / continua (AC/DC), tensión, corriente y potencia |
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
| BMC / IPMI | Controlador de gestión remota del servidor (encendido, consola, sensores) independiente del SO. | iDRAC/iLO. | servidor, Redfish |
| PDU | Regleta de distribución eléctrica para rack. | PDU A+B. | UPS, rack |
| UPS | Batería/energía de respaldo ante cortes eléctricos. | Apagado ordenado. | PDU |
| GPU | Procesador gráfico; también usado para cómputo paralelo. | Integrada o dedicada. | VRM, PCIe |
| NIC (adaptador de red) | Tarjeta/interfaz que conecta un equipo a la red. | Ethernet 1 GbE, SFP+. | switch, router, Ethernet, Wi-Fi, dirección MAC, PCIe |
| Switch | Equipo que conecta dispositivos dentro de una misma red local (LAN). | Switch ToR en rack. | NIC, VLAN, Ethernet, dirección MAC |
| Router | Equipo que conecta redes distintas y enruta tráfico entre ellas. | Borde LAN/Internet. | switch, firewall |
| Access Point (AP) | Punto de acceso que brinda Wi-Fi a una red cableada. | AP en oficina. | switch, Wi-Fi, SSID |
| Patch panel | Panel donde termina el cableado estructurado para conectarlo ordenadamente al switch. | Parcheo en rack. | switch, rack |
| RJ45 | Conector típico de cable de red de par trenzado. | Cable Cat6 con RJ45. | NIC, switch, Ethernet, par trenzado |
| SFP/SFP+ | Puerto/módulo para fibra o DAC en equipos de red/servidores. | Enlace 10G DAC. | NIC, switch |
| PoE | Alimentación eléctrica entregada por el cable de red Ethernet. | AP alimentado por switch. | switch, AP |
| tar | Herramienta para agrupar archivos/directorios en un solo archivo (.tar/tarball); suele combinarse con compresión. | `tar -czvf backup.tar.gz carpeta/`. | backup, compresión |
| Tarball | Archivo resultante de `tar` (agrupa muchos archivos en uno), comprimido o no. | `proyecto.tar.gz`. | tar, compresión |
| Compresión | Reducir tamaño de datos con un algoritmo (gzip, xz, zstd, etc.). | `.tar.gz` = tar + gzip. | tar, backup |
| Tensión, corriente y potencia | Tensión (V, voltios) es la 'presión' eléctrica; corriente (I, amperios) es la carga que circula; potencia (P, watts) es la energía por segundo: `P = V × I`. | A 12 V, 120 W son 10 A; a 1,2 V son 100 A (por eso existe el VRM). | VRM, PSU, corriente alterna / continua (AC/DC) |
| Resistencia (Ω) | Oposición de un material o componente al paso de la corriente; parte de la energía se convierte en calor. | Contactos flojos o cables finos se calientan por resistencia eléctrica. | tensión, corriente y potencia |
| Corriente alterna / continua (AC/DC) | Alterna (AC) cambia de sentido periódicamente (red eléctrica); continua (DC) mantiene un sentido y polaridad fijos (la que usan los chips). | La fuente (PSU) convierte AC de pared en DC de 12 V, 5 V y 3,3 V. | PSU, tensión, corriente y potencia |
| Transistor | Interruptor electrónico sin partes móviles hecho con material semiconductor; abre o cierra el paso de corriente según una señal de control. | Los MOSFET del VRM y los miles de millones de la CPU son transistores. | MOSFET, VRM, CPU |
| Bobina (inductor) | Componente (arrollamiento de cobre, a menudo con núcleo) que se opone a cambios bruscos de corriente y almacena energía en un campo magnético. | En el VRM ('choke') suaviza los pulsos del MOSFET junto al capacitor. | VRM, capacitor, PWM |
| Capacitor | Componente que almacena energía eléctrica en un campo eléctrico y la libera rápido; filtra y estabiliza tensiones. | Por eso una fuente apagada aún conserva carga peligrosa un tiempo. | VRM, bobina (inductor), seguridad eléctrica y ESD |
| PWM | Modulación por ancho de pulso: técnica para controlar energía encendiendo y apagando un interruptor a alta frecuencia y variando el tiempo en 'on'. | El controlador PWM del VRM regula el voltaje que recibe la CPU. | VRM, MOSFET |
| Seguridad eléctrica y ESD | Buenas prácticas al manipular hardware: riesgo de descarga eléctrica (capacitores de la PSU) y de descarga electrostática (ESD, electricidad estática del cuerpo) que daña chips. | Desconectar de la red, esperar descarga, usar pulsera antiestática o tocar masa metálica. | PSU, capacitor |
| Ethernet | Familia de tecnologías y estándares (IEEE 802.3) para redes cableadas locales: define tramas, direcciones MAC y señales sobre cobre o fibra. | Ethernet sobre par trenzado RJ45 a 1, 2,5 o 10 Gbps. | NIC, trama (frame), dirección MAC, par trenzado |
| Wi-Fi | Nombre comercial de redes inalámbricas locales basadas en estándares IEEE 802.11; transmiten por radio en bandas de 2,4, 5 y 6 GHz. | Una NIC Wi-Fi usa módulo de radio y antenas en vez de cable. | NIC, access point (AP), PHY |
| Dirección MAC | Identificador físico de 48 bits asignado a una interfaz de red (NIC) para identificarla dentro de una red local (Capa 2). | La trama lleva MAC de origen y MAC de destino. | NIC, trama (frame), ethernet |
| Trama (frame) | Unidad de datos de la capa de enlace (L2): encapsula un paquete agregando cabecera con MAC de origen/destino, tipo de protocolo y CRC. | La NIC arma la trama al enviar y la verifica al recibir. | dirección MAC, CRC, NIC |
| PHY | Capa física o transceptor PHY (*Physical Layer*): circuito que convierte los bits digitales de la NIC en señales físicas del medio (voltajes, luz u ondas de radio) y viceversa. | En la NIC trabaja junto al controlador MAC: uno arma la trama, el otro genera la señal. | NIC, fibra óptica, ethernet |
| CRC | Código de redundancia cíclica (*Cyclic Redundancy Check*): valor matemático incluido al final de la trama que permite detectar si los bits llegaron alterados. | Si el CRC calculado no coincide, la NIC descarta la trama dañada. | trama (frame), NIC |
| DMA | Acceso directo a memoria (*Direct Memory Access*): mecanismo por el que un dispositivo como la NIC escribe o lee datos en la RAM sin que la CPU copie byte por byte. | La NIC deja el paquete en RAM y recién ahí interrumpe al SO. | NIC, interrupción (IRQ), driver (controlador) |
| Interrupción (IRQ) | Señal por la que un dispositivo de hardware avisa al procesador/SO que necesita atención (por ejemplo, llegó un paquete de red). | Las NIC modernas agrupan avisos con *interrupt moderation* para no saturar la CPU. | NIC, driver (controlador), DMA |
| Driver de red / controlador MAC | El driver de red es el software del SO que habla con la NIC; el controlador MAC es la lógica hardware de la NIC que arma/lee tramas y decide a qué MAC responden. | El driver entrega paquetes a la NIC y recoge los que despiertan por interrupción. | driver (controlador), NIC, dirección MAC |
| Modo promiscuo | Modo de configuración de una NIC en el que entrega al sistema todas las tramas que escucha en la red, no solo las dirigidas a su MAC. | Lo usan analizadores como Wireshark o `tcpdump` para diagnosticar. | NIC, dirección MAC |
| Multicast / broadcast | Destinos de tráfico que no son un solo equipo: *broadcast* va a todos en la red local y *multicast* a un grupo suscripto. | Una NIC recibe lo de su MAC, lo broadcast y el multicast al que está suscrita (salvo modo promiscuo). | dirección MAC, modo promiscuo, switch |
| Par trenzado | Cable de cobre formado por pares de hilos retorcidos entre sí para reducir interferencia electromagnética; lleva conector RJ45 en Ethernet. | Categorías Cat5e, Cat6, Cat6A; sin blindaje (UTP) o con blindaje (STP). | RJ45, ethernet, magnetics |
| Magnetics (transformador RJ45) | Transformador magnético de aislamiento en la interfaz RJ45 que separa eléctricamente la NIC del cable, protege contra sobretensiones y acopla la señal. | Componente clave entre el PHY y el puerto RJ45 en cobre. | NIC, PHY, par trenzado |
| Fibra óptica | Medio físico que transmite datos como pulsos de luz por un núcleo de vidrio o plástico; inmune a interferencia electromagnética y de gran alcance/velocidad. | Se conecta mediante transceivers ópticos en puertos SFP/SFP+. | SFP/SFP+, PHY, ethernet |
| DAC / AOC | Cables de alta velocidad pre-terminados para SFP/QSFP: DAC (cobre pasivo/activo) para distancias muy cortas en rack; AOC (fibra activa) para algo más de distancia. | Conectar dos switches ToR o un servidor a un switch del mismo rack. | SFP/SFP+, rack, fibra óptica |
| Redfish | Estándar moderno de gestión remota de servidores sobre HTTPS/REST que complementa o reemplaza interfaces IPMI tradicionales. | Permite consultar sensores, estado y administrar el servidor remotamente. | BMC / IPMI, servidor |
| macvtap | Driver del kernel Linux que crea interfaces virtuales con MAC propia directamente sobre una NIC física para VMs (expone `/dev/tapN` para QEMU), sin crear un bridge en el host. | VM con IP de la LAN y MAC propia sin tocar la IP del host; limitación: el host no se comunica con ella por defecto. | NIC (adaptador de red), dirección MAC, bridge (puente de red), TAP / TUN, libvirt / virsh |
| MACVLAN | Tecnología del kernel Linux base de `macvtap` que permite crear varias interfaces virtuales con distinta MAC encima de una misma interfaz física. | `ip link add link enp3s0 name macvlan0 type macvlan mode bridge`. | macvtap, NIC (adaptador de red), dirección MAC |
| Bridge (puente de red) | Switch virtual por software dentro del kernel Linux (`br0`) que une interfaces físicas y virtuales en la misma red de capa 2; la IP del host pasa a vivir en `br0`. | Asociar `enp3s0` a `br0` para que las VMs conectadas a `br0` reciban IP del router; `lxcbr0` para contenedores LXC. | switch, TAP / TUN, macvtap, veth, dirección MAC |
| TAP / TUN | Interfaces de red virtuales del kernel para programas en espacio de usuario: TAP transporta tramas de capa 2 (Ethernet) y TUN paquetes IP de capa 3. | QEMU conecta la NIC de una VM a una interfaz TAP o a un dispositivo `macvtap` (`/dev/tapN`). | bridge (puente de red), macvtap, trama (frame) |
| libvirt / virsh | libvirt es la capa estándar de gestión de virtualización que usan KVM/QEMU; `virsh` es su herramienta de línea de comandos para crear, arrancar y configurar VMs. | `virsh list --all`, `virsh edit mi-vm`; en `macvtap` define `<interface type='direct'>`. | macvtap, bridge (puente de red), NAT |
| veth (par Ethernet virtual) | Par de interfaces de red virtuales conectadas como un cable: lo que entra por un extremo sale por el otro; se usa para conectar un contenedor a un bridge. | LXC conecta el contenedor a `lxcbr0` con un par `veth`. | bridge (puente de red), Contenedor de sistema, namespace |
| LXC | Herramienta de contenedores de sistema en Linux: crea entornos aislados que comparten el kernel del host (no son VMs). | `lxc-create -n web -t download -- -d debian -r trixie -a amd64`. | Contenedor de sistema, namespace, cgroup, veth |
| Namespace (Linux) | Mecanismo del kernel que aísla lo que un proceso puede ver (PIDs, red, montajes, usuarios, hostname, etc.). Base del aislamiento de contenedores. | Un contenedor ve solo sus propios procesos y su propia IP. | Contenedor de sistema, cgroup, LXC |
| cgroup (control group) | Mecanismo del kernel que limita y contabiliza recursos que un proceso puede consumir (CPU, RAM, E/S). | Limitar la RAM de un contenedor. | namespace, Contenedor de sistema, LXC |
| Hipervisor | Software/capa que crea y ejecuta máquinas virtuales. Tipo 1 corre directo sobre el hardware; tipo 2 corre sobre un SO anfitrión. | Proxmox VE (tipo 1); QEMU/KVM sobre Linux. | Máquina virtual (VM), Proxmox VE, QEMU |
| Virtualización anidada | Ejecutar un hipervisor/VM dentro de otra máquina virtual, de modo que la VM invitada pueda a su vez virtualizar. | Proxmox VE corriendo dentro de una VM de QEMU/KVM. | hipervisor, KVM, QEMU |
| Proxmox VE | Plataforma de virtualización basada en Debian para administrar VMs (QEMU/KVM) y contenedores (LXC) desde web/CLI. | `https://IP:8006`, `pvenode`, `pct`, `qm`. | hipervisor, LXC, QEMU, Máquina virtual (VM) |
