# Guía de estudio: Administrador de Sistemas (SysAdmin)

1. [Nociones Generales](./docs/sysadmin.md)
2. [ITSM, ITIL y Gestión de Tickets](./docs/itsm.md)
3. [Documentación](./docs/documentation.md)

__Guias__:

- [Instalar programas locales y remotos](./docs/guides/software-installation.md)
- [Auto-hospedaje de servicios web](./docs/guides/self-hosting-web-services.md)
- [Resolver problemas de audio](./docs/guides/audio-troubleshooting.md)
- [Despliegue de Bliss OS (Android-x86) en hardware legacy](./docs/guides/bliss-os-x86-deployment.md)
- [Actualización del PATH del shell para OpenCode (Bash)](./docs/guides/update-shell.md)
- [Ruta de estudio de redes (NetAcad)](./docs/network/guide.md)

__Herramientas (tools)__:

- [GitHub CLI](./tools/github-cli.md)
- [SystemRescue](./tools/system-rescue.md)
- [Clonezilla](./tools/clonezilla.md)
- [Memtest86+](./tools/memtest.md)
- [ShredOS](./tools/shredos.md)
- [Super Grub2 Disk](./tools/supergrub.md)

__Operaciones (ops)__:

- Runbooks:
  - [RB-001: Configurar captura de pantalla (X11)](./ops/runbooks/RB-001-x11-screen-capture.md)
  - [RB-002: Recuperación y fijación de salida de audio analógica (Realtek ALC887-VD)](./ops/runbooks/RB-002-audio-realtek-alc887.md)
  - [RB-003: Extracción de emergencia de datos en equipo sin arranque o disco degradado](./ops/runbooks/RB-003-rescate-datos-fallo-sistema.md)
  - [RB-004: Instalación manual de Input Leap en Debian 12 desde Tarball](./ops/runbooks/RB-004-instalacion-input-leap-tarball.md)
- SOPs:
  - [SOP-001: Respaldo de datos previo a formateo o mantenimiento planificado](./ops/sop/SOP-001-backup-pre-mantenimiento.md)
  - [SOP-002: Despliegue de servicio Systemd a nivel de sistema (Root)](./ops/sop/SOP-002-despliegue-servicio-root.md)
  - [SOP-003: Creación de servicio Systemd a nivel de usuario (`systemd --user`)](./ops/sop/SOP-003-despliegue-servicio-user.md)
  - [SOP-004: Configuración y persistencia de cliente Input Leap en Windows](./ops/sop/SOP-004-cliente-input-leap-windows.md)
  - [SOP-005: Despliegue de Bliss OS 14 en dual-boot mediante GRUB (sin pendrive)](./ops/sop/SOP-005-despliegue-bliss-os-grub.md)
- Incidentes:
  - [INC-2026-12: Pérdida total de salida de audio (PulseAudio / ALSA)](./ops/incidents/inc-2026-12-audio-alc887.md)
- Bitácoras de turno:
  - [2026-12-12 — Turno Tarde](./ops/shift-logs/2026-12-12.md)
  - [2026-12-13 — Turno Mañana / Tarde](./ops/shift-logs/2026-12-13.md)
- Tickets:
  - [INC-012: Sin salida de audio analógica tras arranque en frío](./ops/tickets/pendients/INC-012.md)

__Talleres__:

- [Redes LAN, Caddy y Tailscale](./workshop/taller_redes_lan_caddy_tailscale-v2.md)

__Organización del repositorio__:

- [Estructura y reglas de organización](./ESTRUCTURA.md)
