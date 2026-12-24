# Guía de estudio: Administrador de Sistemas (SysAdmin)

1. [Nociones Generales](./docs/sysadmin.md)
2. [ITSM, ITIL y Gestión de Tickets](./docs/itsm.md)
3. [Documentación](./docs/documentation.md)
4. [Hardware y componentes físicos](./docs/hardware.md)
5. [Glosario (canónico)](./docs/glosario.md)

__Guias__:

- [Instalar programas locales y remotos](./docs/guides/software-installation.md)
- [Auto-hospedaje de servicios web](./docs/guides/self-hosting-web-services.md)
- [Resolver problemas de audio](./docs/guides/audio-troubleshooting.md)
- [Despliegue de GLPI con Docker Compose](./docs/guides/despliegue_de_glpi_con_docker_compose.md)
- [Ruta de estudio GLPI 12 (N1–N2)](./docs/guides/sistema-glpi.md)
- [Instalación y ejecución de QEMU/KVM](./docs/guides/config-exec-qemu.md)
- [Instalación y configuración de Samba](./docs/guides/instalacion-samba.md)
- [Guía de instalación y ejecución de Tailscale](./docs/guides/guia-tailscale.md)
- [Guía completa de ssh-keygen](./docs/guides/guia-ssh-keygen.md)
- [Despliegue de Bliss OS (Android-x86) en hardware legacy](./docs/guides/bliss-os-x86-deployment.md)
- [Actualización del PATH del shell para OpenCode (Bash)](./docs/guides/update-shell.md)
- [Acceso remoto RDP entre Linux y Windows (LAN y Tailscale)](./docs/guides/acceso-remoto-rdp-linux-windows.md)
- [Ruta de estudio de redes (NetAcad)](./docs/network/guide.md)

__Flujos de trazabilidad (flow)__:

- [Índice de flujos operativos](./flow/README.md)
- [GLPI — Access denied en base de datos durante instalación](./flow/glpi-db-access-denied.md)
- [Audio Realtek ALC887 — sin salida tras arranque en frío](./flow/audio-alc887-pulseaudio.md)
- [Input Leap — despliegue server Linux + cliente (Windows/Linux)](./flow/input-leap-deployment.md)
- [Samba SMB — unidades fantasma en Windows tras reinicio sin credenciales persistentes](./flow/samba-smb-windows-ghost-drives.md)
- [Acceso remoto RDP entre Linux y Windows (hotspot → Tailscale)](./flow/rdp-acceso-remoto-hotspot-tailscale.md)
- [RDP — Windows no crea el listener `rdp-tcp` (`TermService` colgado)](./flow/rdp-term-service-listener-windows.md)

__Herramientas (tools)__:

- [GitHub CLI](./tools/github-cli.md)
- [GLPI](./tools/glpi.md)
- [QEMU](./tools/qemu.md)
- [Samba](./tools/samba.md)
- [Tailscale](./tools/tailscale.md)
- [xrdp](./tools/xrdp.md)
- [FreeRDP](./tools/freerdp.md)
- [SystemRescue](./tools/system-rescue.md)
- [Clonezilla](./tools/clonezilla.md)
- [Memtest86+](./tools/memtest.md)
- [ShredOS](./tools/shredos.md)
- [Super Grub2 Disk](./tools/supergrub.md)
- [tar](./tools/tar.md)

__Operaciones (ops)__:

- Runbooks:
  - [RB-001: Configurar captura de pantalla (X11)](./ops/runbooks/RB-001-x11-screen-capture.md)
  - [RB-002: Recuperación y fijación de salida de audio analógica (Realtek ALC887-VD)](./ops/runbooks/RB-002-audio-realtek-alc887.md)
  - [RB-003: Extracción de emergencia de datos en equipo sin arranque o disco degradado](./ops/runbooks/RB-003-rescate-datos-fallo-sistema.md)
  - [RB-004: Instalación manual de Input Leap en Debian 12 desde Tarball](./ops/runbooks/RB-004-instalacion-input-leap-tarball.md)
  - [RB-005: Resolución de error Access Denied en base de datos durante instalación de GLPI](./ops/runbooks/RB-005-error-permisos-bd-glpi.md)
  - [RB-006: Limpieza de unidades SMB fantasma en Windows (no se desconectan tras caída del servidor)](./ops/runbooks/RB-006-limpieza-unidades-smb-fantasma-windows.md)
  - [RB-007: Restaurar el listener `rdp-tcp` (puerto 3389) cuando `TermService` está colgado en Windows](./ops/runbooks/RB-007-restaurar-listener-rdp-termservice-windows.md)
- SOPs:
  - [SOP-001: Respaldo de datos previo a formateo o mantenimiento planificado](./ops/sop/SOP-001-backup-pre-mantenimiento.md)
  - [SOP-002: Despliegue de servicio Systemd a nivel de sistema (Root)](./ops/sop/SOP-002-despliegue-servicio-root.md)
  - [SOP-003: Creación de servicio Systemd a nivel de usuario (`systemd --user`)](./ops/sop/SOP-003-despliegue-servicio-user.md)
  - [SOP-004: Configuración y persistencia de cliente Input Leap en Windows](./ops/sop/SOP-004-cliente-input-leap-windows.md)
  - [SOP-007: Configuración y persistencia de cliente Input Leap en Linux (systemd --user)](./ops/sop/SOP-007-cliente-input-leap-linux.md)
  - [SOP-005: Despliegue de Bliss OS 14 en dual-boot mediante GRUB (sin pendrive)](./ops/sop/SOP-005-despliegue-bliss-os-grub.md)
  - [SOP-006: Mapeo persistente de unidades SMB en Windows (Samba sobre Tailscale)](./ops/sop/SOP-006-mapeo-persistente-unidades-smb-windows.md)
  - [SOP-008: Mapeo persistente de unidades SMB en Linux (Samba sobre Tailscale)](./ops/sop/SOP-008-mapeo-persistente-unidades-smb-linux.md)
- Incidentes:
  - [INC-2026-12: Pérdida total de salida de audio (PulseAudio / ALSA)](./ops/incidents/inc-2026-12-audio-alc887.md)
  - [INC-2026-15: Bloqueo de instalación de GLPI por Access Denied en MariaDB](./ops/incidents/inc-2026-15-glpi-db-access-denied.md)
  - [INC-2026-20: Unidades SMB "fantasma" en Windows tras caída/reinicio sin credenciales persistentes](./ops/incidents/inc-2026-20-samba-unidades-fantasma-windows.md)
  - [INC-2026-24: Windows no crea el listener `rdp-tcp` por `TermService` colgado y certificado RDP sin clave privada](./ops/incidents/inc-2026-24-rdp-term-service-listener-windows.md)
- Bitácoras de turno:
  - [2026-12-12 — Turno Tarde](./ops/shift-logs/2026-12-12.md)
  - [2026-12-13 — Turno Mañana / Tarde](./ops/shift-logs/2026-12-13.md)
  - [2026-12-15 — Turno Mañana](./ops/shift-logs/2026-12-15.md)
  - [2026-12-20 — Turno Mañana / Noche](./ops/shift-logs/2026-12-20.md)
  - [2026-12-24 — Turno Mañana / Tarde](./ops/shift-logs/2026-12-24.md)
- Tickets:
  - [INC-012: Sin salida de audio analógica tras arranque en frío](./ops/tickets/pendients/INC-012.md)
  - [INC-013: Error Access Denied al inicializar base de datos en instalador web de GLPI](./ops/tickets/pendients/INC-013.md)
  - [INC-014: Unidades SMB persistentes no reconectan y quedan fantasma tras reinicio del cliente Windows](./ops/tickets/pendients/INC-014.md)
  - [INC-015: Windows no levanta el listener `rdp-tcp` en el puerto 3389 y falla la conexión RDP desde Linux](./ops/tickets/pendients/INC-015.md)

__Talleres__:

- [Redes LAN, Caddy y Tailscale](./workshop/taller_redes_lan_caddy_tailscale-v2.md)

__Organización del repositorio__:

- [Estructura y reglas de organización](./ESTRUCTURA.md)
