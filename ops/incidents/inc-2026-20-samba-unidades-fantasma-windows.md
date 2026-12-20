# INC-2026-20: Unidades SMB "fantasma" en Windows tras caída/reinicio sin credenciales persistentes

## Metadatos
- **ID:** INC-2026-20
- **Ticket asociado:** [INC-014](../tickets/pendients/INC-014.md)
- **Fecha:** 2026-12-20
- **Servicio afectado:** Recursos compartidos SMB (Samba) consumidos desde cliente Windows sobre Tailscale
- **Severidad:** Media (P3 — 1 estación de trabajo, acceso a archivos compartidos interrumpido)
- **Anterior:** [INC-014](../tickets/pendients/INC-014.md)
- **Siguiente:** [RB-006](../runbooks/RB-006-limpieza-unidades-smb-fantasma-windows.md)
- **Relacionados:** [SOP-006](../sop/SOP-006-mapeo-persistente-unidades-smb-windows.md), [Guía: Instalación y configuración de Samba](../../docs/guides/instalacion-samba.md), [Bitácora 2026-12-20](../shift-logs/2026-12-20.md)

## Resumen ejecutivo
Tras reiniciar el equipo cliente Windows, las unidades de red SMB mapeadas al servidor Samba (accesible por Tailscale) no se reconectaron porque las credenciales no estaban guardadas de forma persistente. Al guardar nuevamente las credenciales y remapear, quedaron referencias "fantasma" de las unidades caídas que no se podían desconectar por los medios normales. Se resolvió purgando entradas de mapeo/mount points en el Registro, reiniciando el servicio cliente SMB (`LanmanWorkstation`) y el Explorador de Windows.

## Línea de tiempo
- **Apertura (2026-12-20)** — Luego de un reinicio del cliente Windows, las unidades SMB previamente mapeadas no reconectan automáticamente.
- **Detección de causa inicial** — Se confirma que no existían credenciales persistentes guardadas para el servidor SMB (IP/DNS de Tailscale).
- **Mitigación de autenticación** — Se guardan credenciales con `cmdkey` para la IP Tailscale (usuario de área) y el nombre MagicDNS/hostname (usuario admin) y se remapean las unidades con `net use ... /persistent:yes`.
- **Segundo síntoma** — Al intentar desconectar las unidades caídas/quedadas en estado inconsistente, `net use ... /delete`/Explorador no las elimina correctamente: siguen apareciendo desconectadas o Windows indica que no existen.
- **Contención/recuperación** — Se purgan claves de mapeo en `HKU\*\Network` y caché de `MountPoints2` asociadas al servidor, se reinicia `LanmanWorkstation` y se reinicia `explorer.exe`.
- **Cierre** — Las unidades quedan limpias y se remapean correctamente con credenciales persistentes.

## Causa raíz (RCA)
1. **Causa primaria (autenticación):** las unidades SMB se mapearon sin persistir credenciales en el Administrador de credenciales de Windows (`cmdkey` / Credential Manager). Tras el reinicio del cliente, Windows no disponía de credenciales reutilizables para reestablecer la sesión SMB, por lo que las unidades no pudieron reconectar.
2. **Causa secundaria (estado inconsistente en cliente):** las reconexiones fallidas/degradadas dejaron mapeos y referencias de punto de montaje en estado inconsistente (registro de red del perfil y caché de `MountPoints2`/Explorador). En ese estado, la desconexión normal no eliminó completamente las entradas visuales/lógicas, generando unidades "fantasma".

## Qué funcionó bien y qué falló
- **Qué funcionó bien:** El servidor Samba y la resolución/acceso por Tailscale permitieron restablecer la conectividad una vez persistidas las credenciales; la limpieza de Registro + reinicio de `LanmanWorkstation`/Explorer restauró el estado del cliente.
- **Qué falló:** El mapeo inicial no incluyó persistencia de credenciales (`cmdkey`) ni un procedimiento estándar; no existía runbook para limpiar mapeos SMB fantasma en Windows.

## Plan de acción
1. Estandarizar el mapeo persistente de unidades SMB en Windows (credenciales con `cmdkey` + `net use /persistent:yes`) en [SOP-006](../sop/SOP-006-mapeo-persistente-unidades-smb-windows.md) (Responsable: Pablo — Completado: 2026-12-20).
2. Documentar la limpieza forzada de unidades fantasma (registro/MountPoints2 + reinicio de servicios/UI) en [RB-006](../runbooks/RB-006-limpieza-unidades-smb-fantasma-windows.md) (Responsable: Pablo — Completado: 2026-12-20).
3. Actualizar [instalacion-samba.md](../../docs/guides/instalacion-samba.md) para enlazar SOP/RB de conexión Windows y troubleshooting (Responsable: Pablo — Completado: 2026-12-20).
