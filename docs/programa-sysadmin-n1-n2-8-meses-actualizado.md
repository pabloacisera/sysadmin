# Programa SysAdmin N1 y N2 (8 meses) — versión actualizada

> **Estado:** documento agregado (no reemplaza el PDF original). Fuente base: texto original de `Programa_SysAdmin_N1_N2_8_Meses.pdf`, actualizado con bloques de empleabilidad. El PDF disponible actualmente en la raíz del repo es `Programa_SysAdmin_N1_N2_8_Meses_actualizado_v2.pdf`.  
> **Enfoque de empleabilidad:** fundamentos y operaciones IT para primeras oportunidades en soporte/administración junior (Help Desk, Service Desk, IT Support, NOC, Junior SysAdmin, Infrastructure Support). No promete formación de “experto” en 8 meses.

## DISEÑO CURRICULAR Y GUÍA DE PREPARACIÓN DOCENTE
### Administración de Sistemas: SysAdmin N1 y N2
Programa integral de 8 meses (4 meses N1 + 4 meses N2) optimizado para hardware sin virtualización, conectividad móvil y progresión real por dependencias.

## 1. Arquitectura Pedagógica y Restricciones del Entorno
Este programa resuelve el problema clásico de secuencia de aprendizaje («el huevo o la gallina») partiendo de alumnos que llegan con laptops con Windows, sin soporte de virtualización por hardware (sin VMs ni WSL2), con memoria RAM limitada y conexión a internet mediante hotspot de teléfono celular.

| Dimensión | Decisión Técnica y Pedagógica |
|---|---|
| Duración y Estructura | 8 meses totales (~32 semanas): Meses 1 a 4 (SysAdmin N1) y Meses 5 a 8 (SysAdmin N2). Cada unidad combina teoría aplicada, laboratorio práctico con verificación y documentación operativa obligatoria. |
| Entorno Local (Meses 1–4) | Se elimina por completo la dependencia de VirtualBox, VMware, Docker Desktop y WSL2. En el Mes 1 se prepara un pendrive con Ventoy/Rufus, se particiona el disco de forma segura y se instala Linux en Dual Boot junto a Windows. |
| Conectividad y Datos Móviles | Las imágenes ISO y paquetes base se distribuyen en clase mediante pendrives preparados por el docente para no consumir datos del celular. Las prácticas de red siguen progresión física: Cable Ethernet → Wi-Fi/Impresoras → TCP/IP/HTTP → Tailscale. |
| Entorno Remoto (Meses 5–8) | Recién cuando los alumnos dominan redes, firewall y Tailscale, pasan a servidores reales gratuitos en nube (Oracle Cloud Always Free, Google Cloud e2-micro y GitHub Codespaces como entorno auxiliar). |
| Bases de Datos e IA | Se incorpora respaldo lógico ligero en N1 y administración operativa de bases de datos (MariaDB/PostgreSQL, consultas SQL de auditoría, limpieza de duplicados y backups verificados) en N2, cerrando con automatización (GitHub Actions, n8n) e IA aplicada (Chat con Skills y Agentes CLI). |

**Regla de Oro del Curso:** Ninguna práctica se considera aprobada sin su registro documental (bitácora, runbook o informe de incidente) y sin verificar que el entorno queda funcional tras cada cambio.

### Reglas transversales de empleabilidad (agregadas)

- **Troubleshooting por capas en cada práctica:** usar plantilla fija `alcance → reproducir → conectividad → DNS/IP → autenticación → permisos → servicio/proceso → logs → hipótesis → cambio mínimo → validación → evidencia/rollback`. (Referencia del repo: `docs/guides/metodo-troubleshooting.md`).
- **Regla de las 4 preguntas por tecnología/lab:** ¿dónde se usa en un trabajo real? ¿qué problema resuelve? ¿cómo se diagnostica cuando falla? ¿cómo demuestro que sé administrarla?
- **Entregable tipo portfolio por caso (no solo “funcionó”):** ticket/ficha con síntoma, alcance/impacto, diagnóstico, causa, fix, validación, rollback y evidencia (captura/salida/comando).
- **Simulación de atención:** al menos 1 escenario por unidad se responde como caso de mesa de ayuda/NOC (qué le preguntás al usuario, qué verificás, cómo comunicás y cuándo escalás).

## 2. Cadena de Dependencias (Orden Correcto de Enseñanza)

| Orden | Bloque Temático | Por qué va en este lugar (Dependencia Pedagógica) |
|---|---|---|
| Paso 1 | Hardware de la computadora y fundamentos de Sistemas Operativos | No se puede administrar sistemas sin identificar las partes físicas que se administran (CPU, RAM, discos, placas/adaptadores de red, puertos, fuente) ni entender cómo el SO abstrae y controla ese hardware. |
| Paso 2 | Documentación, Respaldo Previo y Ticketing/ITSM básico | Antes de tocar particiones o comandos destructivos, el alumno debe saber respaldar sus datos, registrar pasos/errores/evidencias y abrir/gestionar un ticket. |
| Paso 3 | ISOs, Ventoy/Rufus, Particiones y Dual Boot | Sin virtualización ni WSL2, instalar Linux junto a Windows es la base que habilita tener un entorno real nativo y liviano. |
| Paso 4 | Consola (Bash/PowerShell), Usuarios, Privilegios, Servicios y Soporte de puesto Windows | Con ambos sistemas operativos instalados, se aprende a operar el sistema, permisos, procesos, servicios locales y diagnóstico básico de puesto. |
| Paso 5 | Almacenamiento Local, Unidades de Red y Backups | Se domina el disco local, carpetas compartidas en LAN, unidades de red y copias verificadas (archivos y volcados ligeros). |
| Paso 6 | Redes: Cable Ethernet → WiFi → HTTP/Transferencia + diagnóstico por síntoma | Se construye el modelo mental desde el cable físico y periféricos inalámbricos hasta puertos, clientes, servidores, transferencia y fallas típicas de soporte. |
| Paso 7 | Troubleshooting, Firewalls, Tailscale y Soporte Remoto (RDP) | Permite diagnosticar fallas por capas, unir nodos detrás de hotspots celulares y dar soporte remoto seguro. |
| Paso 8 | Servidores Cloud, Samba AD DC, DNS/DHCP, Web, Bases de Datos y Nube Privada | Sobre la malla Tailscale se montan servidores reales, directorio centralizado, servicios de red, proxies web, motores SQL operativos y servicios autoalojados (Nextcloud). |
| Paso 9 | Automatización (Actions/n8n), Monitoreo/Turno e IA para SysAdmin | Solo se automatiza y delega a agentes IA aquello que el alumno ya sabe construir, auditar y reparar manualmente; se cierra con operación tipo NOC/help desk. |

## 3. Etapa I: SysAdmin N1 (Meses 1 a 4)
### NIVEL 1 · FUNDAMENTOS DE HARDWARE/SO, INSTALACIÓN, SOPORTE DE PUESTO, ALMACENAMIENTO Y REDES LOCALES

#### Mes 1: Fundamentos de Hardware y Sistemas Operativos, Documentación y Dual Boot
**Teoría:**
- Partes de una computadora (base física del trabajo de SysAdmin): placa madre, CPU (núcleos/hilos, frecuencia), memoria RAM (capacidad, volatilidad, DDR), almacenamiento (HDD vs. SSD SATA vs. NVMe, interfaz y rendimiento), fuente de alimentación, refrigeración, puertos (USB, HDMI/DP, audio) y factor de forma (notebook/desktop).
- Adaptadores y conectividad: tarjeta/adaptador de red Ethernet (RJ45, velocidad 100/1000 Mbps), adaptador Wi-Fi (2.4/5 GHz), Bluetooth, controladores y cómo el sistema los reconoce (dispositivos y drivers).
- Discos, memorias y arranque (énfasis práctico): diferencia entre RAM (ejecución temporal) y disco (persistencia); qué guarda el firmware (UEFI/BIOS) y qué ocurre al encender (POST → firmware → bootloader → kernel → sistema).
- Sistemas operativos: qué son y cómo el usuario manipula hardware a través del SO: rol del kernel, drivers/controladores, gestión de procesos, memoria, sistema de archivos y permisos; espacio de usuario vs. kernel; llamadas al sistema; por qué el usuario no accede al hardware “directo” sino mediante el SO, la shell y las herramientas.
- Documentación operativa: rol del SysAdmin; diferencia entre bitácora, manual de procedimientos (runbook), informe de incidente y denuncia/reporte técnico; formato Markdown y Git básico.
- Medios de instalación y particionado: qué es una imagen ISO y verificación de integridad (`sha256sum`); firmware UEFI vs. Legacy; tablas de particiones GPT vs. MBR; sistemas de archivos (`NTFS`, `ext4`, `FAT32`, `swap`); gestor de arranque GRUB y cadena de inicio.

**Práctica y Laboratorios:**
- Lab 1.0 (reconocimiento de hardware): Identificar en el equipo real (o ficha técnica) CPU, RAM instalada/máxima, tipo de disco, adaptador de red Ethernet/Wi-Fi y modo de firmware (UEFI/Legacy). En Linux/Windows relevar la misma información con herramientas del SO (`lsblk`, `lscpu`, `free -h`, `ip link` / Administrador de dispositivos) y documentar la relación “componente físico ↔ cómo lo ve el SO”.
- Lab 1.1: Crear repositorio de operaciones con plantillas de bitácora, runbook e incidente; ejecutar respaldo preventivo de archivos personales antes de modificar discos.
- Lab 1.2: Crear pendrive multiboot con Ventoy (y alternativa con Rufus), verificar hashes de ISOs, iniciar en modo Live y reducir partición de Windows de forma segura usando Administración de Discos y GParted.
- Lab 1.3: Instalar Linux en Dual Boot (particionado manual `/`, `swap`, `/home`), verificar arranque en ambos sistemas y simular/reparar una pérdida de entrada en GRUB/UEFI.

**Agregado (empleabilidad / ITSM):**
- **Lab 1.4 (reporte de usuario + ticket):** simular una solicitud/incidente de usuario (“mi equipo no arranca / no tengo audio / no veo mi disco”), tomar datos mínimos (quién, qué, cuándo, impacto, qué cambió), abrir un ticket (INC/REQ), registrar diagnóstico y cierre con evidencia.

**Preparación del Docente:** Ficha de inventario de hardware por equipo; pendrives de aula con Ventoy ya cargado con la ISO de Linux elegida y GParted Live (para evitar descargas por datos móviles); checklist de respaldo previo; guía paso a paso de particionado seguro; plantillas en Markdown de bitácora, runbook e informe de incidente; plantilla de ticket.

#### Mes 2: Consola (Bash y PowerShell), Usuarios, Privilegios, Servicios y Soporte de Puesto Windows
**Teoría:**
- Arquitectura del sistema de archivos en Linux (`/etc`, `/var`, `/home`, `/usr`, `/tmp`) frente a rutas de Windows; filosofía de texto plano en Bash vs. pipeline de objetos en PowerShell.
- Gestión de identidades, grupos, permisos (`rwx`, `chmod`, `chown`, `setgid`, ACLs) y privilegios elevados (`sudo`, `visudo`, UAC).
- Ciclo de vida de procesos, consumo de recursos, demonios/servicios (`systemd` y Servicios de Windows) y tareas programadas (`cron`, timers, Programador de Tareas).

**Agregado (soporte de puesto Windows 10/11 cliente, sin Windows Server):**
- Diagnóstico de puesto Windows 10/11 (laptops de los alumnos): cuentas locales/perfiles, UAC, Administrador de tareas, Servicios (`services.msc`), Visor de eventos, espacio en disco, inicio, Windows Update.
- Red en Windows: `ipconfig`, `ping`, `nslookup`, `tracert`, `Test-NetConnection`, perfiles de red/firewall.
- Casos típicos de help desk: no navega, impresora no imprime, unidad de red no conecta, aplicación no abre, PC lenta, sesión bloqueada, actualización fallida.
- Instalación/remoción segura de software y drivers; impresoras (cola, Spooler, driver, puerto, prueba de impresión). (Referencia repo: `docs/guides/soporte-puesto-windows-10-11.md`).

**Agregado (ITSM/GLPI):**
- Práctica de mesa de ayuda en GLPI: crear ticket, clasificar INC/REQ, asignar impacto/urgencia/prioridad/SLA, primera respuesta, pedir datos al usuario, registrar notas, resolver/escalar y cerrar con evidencia.

**Práctica y Laboratorios:**
- Lab 2.1: Analizar un archivo de registro (log) extenso usando redirecciones, pipes y filtros (`grep`, `awk`, `sed`, `sort`, `uniq`) en Bash y su equivalente en PowerShell.
- Lab 2.2: Implementar la matriz de usuarios, grupos y carpetas departamentales de una pyme ficticia con principio de mínimo privilegio y auditar intentos de acceso denegado.
- Lab 2.3: Monitorear carga de CPU/RAM, crear un servicio propio con systemd y un temporizador de mantenimiento, provocar una falla intencional y diagnosticarla con `journalctl`.
- **Lab 2.4 (help desk Windows 10/11):** resolver 3 tickets de puesto (ej. PC lenta / impresora no imprime / no navega) usando checklist, comandos Windows, evidencia y cierre en ticket.
- **Lab 2.5 (GLPI):** operar el ciclo completo de un ticket (apertura → triaje → diagnóstico → resolución → cierre) respetando SLA y comunicación con el usuario.

**Preparación del Docente:** Archivo auth.log sintético de 5.000 líneas con eventos reales y anomalías; enunciado de la pyme ficticia (6 usuarios y 3 áreas); script reversible que rompe permisos y rutas para prácticas de diagnóstico; rúbrica de verificación; casos de tickets Windows 10/11; instancia GLPI o formulario de simulación.

#### Mes 3: Almacenamiento Local, Unidades de Red y Backups (Archivos y Datos)
**Teoría:**
- Dispositivos de bloque, particiones, montaje manual y persistente (`/etc/fstab` con UUID y opción `nofail`), diagnóstico de disco lleno e inodos.
- Compartición de recursos en red local: creación de carpetas dedicadas y mapeo como unidades de red (SMB/CIFS) frente al uso y límites de plataformas de sincronización en nube como Google Drive (bloqueo de archivos, conflictos de versión, dependencia de internet).
- Estrategias de backup (regla 3-2-1, completo vs. incremental), verificación de integridad con hashes y noción de consistencia en respaldos de bases de datos (volcado lógico vs. copia de archivo en caliente usando SQLite como ejemplo liviano).

**Práctica y Laboratorios:**
- Lab 3.1: Configurar montaje persistente de una partición/volumen de datos, simular un error en fstab y recuperarlo sin perder arranque.
- Lab 3.2: Crear una carpeta dedicada con permisos por grupo, compartirla en red local, conectarla como unidad de red desde otro equipo y documentar diferencias operativas frente a Google Drive (control, privacidad, dependencia de internet, costos y colaboración). Este laboratorio deja planteado el problema que se resuelve en el Mes 7 con una nube privada propia.
- Lab 3.3: Programar un backup incremental con `rsync`/`tar` y un volcado lógico consistente de una base SQLite de inventario, simular borrado accidental y ejecutar restauración completa verificada con `sha256sum`.

**Agregado (soporte):**
- **Lab 3.4 (ticket SMB/unidad de red):** “un usuario no accede al recurso compartido, otro sí”; diagnosticar por capas (red/DNS/nombre, credenciales, permisos, servicio SMB, mapeo en cliente Windows/Linux) y cerrar ticket con evidencia.

**Preparación del Docente:** Carpeta de prueba con archivos de distintos tamaños y una base SQLite de ejemplo; guía de configuración de recursos compartidos entre Linux y Windows; script de simulación de disco lleno y corrupción de archivos.

#### Mes 4: Redes Físicas e Inalámbricas (Cable → Wi-Fi → TCP/IP, HTTP y Transferencia)
**Teoría:**
- Medios físicos: conexión directa por cable Ethernet (RJ45) y mediante switch/router; direccionamiento IPv4, máscaras de subred, gateway, ARP e ICMP.
- Redes inalámbricas (Wi-Fi): bandas de 2.4 GHz y 5 GHz, canales, interferencia, aislamiento de clientes (AP isolation en routers y hotspots) y administración de impresoras, escáneres y periféricos Wi-Fi (por qué cambian de IP, reservas DHCP e IP fija fuera de rango).
- Modelo cliente-servidor, puertos TCP/UDP, DNS básico, HTTP operativo (servir y consultar recursos, cabeceras, códigos 200/403/404/500) y transferencia de archivos (consola `scp`/`sftp`/`rsync` vs. clientes gráficos como FileZilla).

**Agregado (diagnóstico por síntoma):**
- Casos N1: “tiene IP pero no navega”, “resuelve/no resuelve DNS”, “un host sí y otro no”, “puerto cerrado”, “Wi-Fi conectado sin Internet”.
- Herramientas mínimas: Linux (`ip/ss/ping/traceroute/dig/curl`) y Windows (`ipconfig/ping/tracert/nslookup/Test-NetConnection`).

**Práctica y Laboratorios:**
- Lab 4.1: Conectar dos laptops mediante cable Ethernet, configurar direccionamiento estático en la misma subred, verificar tablas ARP y comprobar alcance/latencia.
- Lab 4.2: Diagnosticar conectividad Wi-Fi/hotspot, configurar una impresora/recurso de red (o cola de impresión/escaneo compartida), resolver aislamiento de clientes y fijar IP por reserva DHCP.
- Lab 4.3: Levantar un servidor HTTP ligero para publicar archivos de prueba en red local y realizar transferencias entre dos equipos comparando consola (`scp`/`sftp`) contra FileZilla, auditando puertos y permisos en destino.
- **Lab 4.4 (troubleshooting de red con ticket):** resolver 3 fallas por síntoma (DNS, gateway, puerto/servicio) documentando capa afectada, comando usado, evidencia y cierre.

**Preparación del Docente:** Cables Ethernet de parcheo (patch cords) y un switch/router portátil de aula para prácticas en pareja sin internet; paquete de archivos livianos de prueba (1–5 MB); impresora de red o entorno simulado de impresión/escaneo.

## 4. Etapa II: SysAdmin N2 (Meses 5 a 8)
### NIVEL 2 · MALLAS PRIVADAS, SERVIDORES CLOUD, DIRECTORIO, BASES DE DATOS, NUBE PRIVADA, AUTOMATIZACIÓN E IA

#### Mes 5: Troubleshooting Sistemático, Firewalls y Tailscale
**Teoría:**
- Metodología de diagnóstico por capas (física/enlace → IP/rutas → DNS → firewall/puerto → servicio → permisos/aplicación) y análisis básico de paquetes (`tcpdump` / Wireshark).
- Seguridad perimetral del host: firewalls con estado (`ufw` / `nftables` y Firewall de Windows), política por defecto de denegar entrada, SSH con pares de llaves (`ed25519`), prevención de fuerza bruta (`fail2ban`) y protocolo anti-autobloqueo.
- Tailscale: redes overlay basadas en WireGuard, NAT traversal, direcciones 100.x, MagicDNS, ACLs y subnet routers para unir equipos detrás de hotspots celulares sin abrir puertos públicos.

**Agregado (soporte remoto):**
- Acceso remoto de escritorio (RDP): diferencia servidor/cliente (`xrdp`/`mstsc`/FreeRDP), diagnóstico por capas (red, puerto 3389, servicio, firewall, auth, certificado), y uso seguro sobre LAN/Tailscale (nunca exponer RDP a Internet).

**Práctica y Laboratorios:**
- Lab 5.1: Resolver 4 fallas de red inducidas (ruta ausente, DNS roto, puerto bloqueado, servicio detenido) aplicando diagnóstico por capas y entregando informe de incidente por cada caso.
- Lab 5.2: Configurar reglas de firewall restrictivas y acceso SSH por llave verificando puertos abiertos antes y después.
- Lab 5.3: Desplegar una red privada con Tailscale uniendo las laptops de los alumnos (conectadas por sus propios celulares), probar acceso por MagicDNS, transferir archivos y aplicar ACLs básicas.
- **Lab 5.4 (soporte remoto RDP):** conectar Windows↔Linux por RDP en LAN y repetir sobre Tailscale; simular falla (servicio/puerto/firewall/credencial) y documentar diagnóstico + escalamiento N1→N2.

**Preparación del Docente:** Script de fallas de red reversibles; guía de configuración de Tailscale y políticas ACL; checklist de seguridad para evitar perder acceso remoto al aplicar reglas de firewall; escenario RDP.

#### Mes 6: Servidores Reales en la Nube (VPS / Cloud Gratuito)
**Teoría:** (igual base)
- Tipos de infraestructura: bare metal, VPS, instancias cloud y entornos efímeros; regiones, zonas de disponibilidad, redes virtuales (VPC/VCN), firewalls de proveedor (Security Lists / Firewall Rules), IP pública vs. privada y gestión de cuotas/alertas de presupuesto.
- Integración de instancias cloud a la malla Tailscale y cierre total del puerto SSH público. Volúmenes de bloque adicionales, snapshots frente a backups reales entre proveedores distintos.

**Agregado (operación NOC):**
- Triage de alertas y turno: qué llegó, impacto, primera verificación, runbook, comunicación, escalamiento, cierre y handover.

**Práctica y Laboratorios:**
- Lab 6.1: Crear y endurecer dos instancias reales en planes gratuitos (Oracle Cloud Always Free y Google Cloud e2-micro, con GitHub Codespaces como entorno auxiliar), unirlas a Tailscale y cerrar el puerto 22 en el firewall público de la nube.
- Lab 6.2: Adjuntar un disco adicional, configurar almacenamiento persistente y automatizar respaldos cruzados entre ambos servidores sobre Tailscale con prueba de restauración y post-mortem.
- **Lab 6.3 (turno/alerta):** simular alerta de servicio caído/disco lleno; ejecutar triage, aplicar runbook, registrar bitácora de turno y handover.

**Preparación del Docente:** Instructivo actualizado con capturas para alta de cuentas y alertas de costo cero en Oracle Cloud y Google Cloud; plan de contingencia ante falta de capacidad en regiones gratuitas; guía de acceso por consola serial de emergencia; guion de alertas.

#### Mes 7: Directorio (Samba AD DC), DNS/DHCP, Web/Proxy, Bases de Datos y Nube Privada (Nextcloud)
**Teoría:**
- Directorio centralizado: arquitectura Active Directory, dominio, OUs, DNS integrado, Kerberos, políticas de grupo (GPO) y recursos compartidos SMB administrados mediante Samba AD DC.
- Servidores Web y Reverse Proxy: publicación de servicios internos, virtual hosts, cabeceras X-Forwarded-*, logs y certificados TLS/HTTPS automáticos con Nginx y Caddy.
- Administración de Bases de Datos para SysAdmin (MariaDB y PostgreSQL): arquitectura cliente-servidor de BD, usuarios, privilegios mínimos (`GRANT`), enlace solo a IP privada/Tailscale, SQL operativo rápido (`SELECT`, `JOIN`, `GROUP BY`/`HAVING` para detectar registros duplicados, limpieza controlada con transacciones `BEGIN`/`ROLLBACK`/`COMMIT`), volcados lógicos (`mariadb-dump`, `pg_dump`) y restauración verificada.
- Nube privada autoalojada: qué resuelve Nextcloud frente a SMB local y Google Drive (soberanía de datos, usuarios, cuotas, sincronización y acceso remoto controlado); arquitectura del servicio (aplicación PHP + base de datos + almacenamiento persistente + reverse proxy HTTPS) como integración de las piezas del mes.

**Agregado (operación de soporte / entorno empresarial, sin Windows Server):**
- Tareas de operador de directorio (Samba AD DC, administrado desde cliente Windows 10/11 o Linux): alta/baja de usuario, reset/desbloqueo de contraseña, grupos, permisos de share, prueba de login, unión de equipo al dominio.
- **DNS y DHCP explícito (Linux):** reserva DHCP, registro A/forwarding, asignación de gateway/DNS; diagnóstico de fallas DNS/DHCP.
- GPO/políticas básicas de puesto (mapeo de unidad, política de contraseña/configuración simple, según alcance de Samba AD).
- (Opcional, empleable) Nociones M365/Google Workspace: alta/baja de cuenta, MFA, reset de acceso, buzón/licencia.

**Práctica y Laboratorios:**
- Lab 7.1: Provisionar un controlador de dominio con Samba AD DC en el servidor cloud, dar de alta usuarios/grupos/shares de la pyme y unir un cliente al dominio sobre Tailscale.
- Lab 7.2: Publicar servicios internos detrás de Nginx y Caddy con HTTPS y dominio dinámico, diagnosticando un fallo inducido de certificado o puerto.
- Lab 7.3: Instalar MariaDB y PostgreSQL escuchando solo en Tailscale; ejecutar auditoría SQL para encontrar y depurar registros duplicados en una tabla de pedidos; automatizar backup lógico hacia el segundo servidor y ejecutar restauración completa verificando conteos.
- Lab 7.4 (Nextcloud, nube privada soberana): Desplegar Nextcloud en la instancia cloud (Google Cloud e2-micro, 1 GB RAM) integrando base de datos, directorio de datos persistente y publicación por reverse proxy con HTTPS (Nginx o Caddy) sobre Tailscale/dominio interno. Crear usuarios y cuotas, probar sincronización/compartición y comparar con SMB local vs. Google Drive. Ajuste por hardware limitado: swap y limitar recursos (PHP-FPM, memory_limit, apps, cron). Alternativa ultraligera: FileBrowser/OwnCloud.
- **Lab 7.5 (DNS/DHCP):** configurar DHCP con reserva y DNS con registro interno; provocar falla (DNS incorrecto / IP duplicada / lease agotado) y resolver con evidencia.
- **Lab 7.6 (tickets de acceso):** resolver tickets de “no puedo iniciar sesión / olvidé contraseña / no veo carpeta compartida” con flujo de mesa de ayuda y registro.

**Preparación del Docente:** Dataset SQL con registros duplicados e inconsistencias; matriz de puertos requeridos por Samba AD DC; subdominios gratuitos (DuckDNS) y entorno de pruebas para certificados TLS; guía de despliegue de Nextcloud para e2-micro (swap, PHP-FPM/recursos, permisos de data dir) y variante ultraligera (FileBrowser/OwnCloud) como plan B; guion DNS/DHCP.

#### Mes 8: Automatización (GitHub Actions, n8n), Monitoreo e IA Aplicada a SysAdmin
**Teoría:**
- Scripting robusto e idempotente con manejo de errores; integración y despliegue continuo (CI/CD) con GitHub Actions conectado por SSH sobre Tailscale; monitoreo de disponibilidad y certificados (Uptime Kuma / chequeos programados).
- Orquestación de flujos y alertas con n8n (webhooks, triggers, manejo de credenciales y notificaciones).
- IA aplicada a SysAdmin en dos modalidades: (1) Chat con Skills y contexto estructurado (diseño de instrucciones con runbooks, análisis de logs, generación de scripts y validación obligatoria contra documentación oficial bajo la regla «no ejecutar nada que no se pueda explicar»); (2) CLI con Agentes (asistentes en terminal con usuario de privilegios mínimos, aprobación humana paso a paso y defensa contra inyección de instrucciones en logs).

**Agregado (cierre de empleabilidad):**
- Simulacro final como **cola de tickets** NOC/help desk: triage, prioridad/SLA, diagnóstico por capas, comunicación al usuario, resolución o escalamiento, post-mortem y actualización de runbook.
- Entregable final: **portfolio de 8–10 casos** (mezcla Windows + Linux + red + AD/DNS/DHCP + ticketing + incidente), cada uno con evidencia.

**Práctica y Laboratorios:**
- Lab 8.1: Construir un pipeline en GitHub Actions que valide y despliegue cambios de configuración en los servidores al hacer push al repositorio.
- Lab 8.2: Desplegar n8n en el servidor y crear un flujo de respuesta que reciba una alerta de caída de servicio, recolecte logs recientes y envíe un reporte por Telegram o correo.
- Lab 8.3 (Proyecto Integrador Final): Resolver un simulacro de incidente multiservicio (red/Tailscale + Samba/Nginx + base de datos) combinando análisis con Chat con Skills y diagnóstico asistido por Agente CLI con permisos restringidos, entregando informe de incidente, post-mortem y runbook actualizado.
- **Lab 8.4 (portfolio/cierre):** presentar 8–10 casos documentados con mapeo “tecnología → uso real → falla típica → diagnóstico → evidencia → rol objetivo”.

**Preparación del Docente:** Esqueleto de workflow de GitHub Actions y flujo base de n8n; log de prueba con una instrucción maliciosa oculta (prompt injection) para entrenar auditoría de seguridad; claves de API con tope de gasto y rúbrica de evaluación final; cola de tickets simulada.

## 5. Matriz Resumen de Preparación Docente

| Mes | Eje Central | Tecnologías Clave | Insumo Crítico del Docente |
|---|---|---|---|
| Mes 1 | Hardware, SO, documentación y Dual Boot | CPU/RAM/discos/NIC, UEFI/BIOS, Markdown, Git, Ventoy, Rufus, GParted, GRUB | Ficha de inventario de hardware, pendrives con ISOs y plantillas de reportes/ticket |
| Mes 2 | Consola, Permisos, Servicios y Soporte Windows | Bash, PowerShell, chmod/ACLs, systemd, cron, Visor de eventos, Servicios, GLPI | Logs sintéticos, script de fallas de permisos, casos de tickets Windows 10/11, GLPI |
| Mes 3 | Almacenamiento y Backups | fstab, SMB/Unidades de red, rsync, SQLite | Guía de shares LAN vs. Drive y dataset de respaldo |
| Mes 4 | Redes Físicas, Wi-Fi y HTTP | Ethernet, Wi-Fi/DHCP, HTTP, scp/sftp, FileZilla, ipconfig/nslookup/Test-NetConnection | Cables RJ45, switch/router de aula e impresora/cola red |
| Mes 5 | Troubleshooting, Tailscale y RDP | tcpdump, ufw/nftables, SSH keys, Tailscale, xrdp/FreeRDP | 4 fallas de red inducidas, guía de ACLs Tailscale, escenario RDP |
| Mes 6 | Servidores Cloud Reales y Operación | Oracle Cloud, Google Cloud, Codespaces, Volúmenes, Uptime Kuma | Guía de cuentas gratuitas, alertas de costo y consola serial, guion de alertas/turno |
| Mes 7 | Directorio, DNS/DHCP, Web, Bases SQL y Nube Privada | Samba AD DC, DNS/DHCP, Nginx, Caddy, MariaDB, PostgreSQL, Nextcloud | Tabla SQL con duplicados, matriz de puertos, DNS, guía Nextcloud e2-micro + variante ligera |
| Mes 8 | Automatización, Monitoreo e IA SysAdmin | GitHub Actions, n8n, Uptime Kuma, Chat con Skills, Agentes CLI | Escenario integrador, prueba de prompt injection y rúbrica, cola de tickets simulada |

## 6. Mapa de evidencias (portfolio)

Cada alumno debe salir con evidencias demostrables:
- 2-3 tickets de soporte Windows (impresora, no navega, RDP/SMB).
- 2 incidentes con RCA (ej. servicio caído, acceso DB/SMB).
- 2 runbooks/SOP (backup, despliegue/servicio, mapeo SMB o RDP).
- 1 caso de AD/DNS/DHCP (alta usuario/reset + resolución de nombre/IP).
- 1 caso de monitoreo/alerta con bitácora de turno.
- 1 simulacro final multiservicio con post-mortem.

**Referencia de implementación en este repo:** `docs/guides/metodo-troubleshooting.md`, `docs/guides/soporte-puesto-windows-10-11.md`, `docs/modulo1/08-itsm-itil-y-tickets.md`, `ops/tickets/`, `ops/incidents/`, `ops/runbooks/`, `ops/sop/`, `ops/shift-logs/`, `flow/`.
