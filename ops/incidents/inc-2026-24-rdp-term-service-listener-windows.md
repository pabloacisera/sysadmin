# INC-2026-24: Windows no crea el listener `rdp-tcp` por `TermService` colgado y certificado RDP sin clave privada

## Metadatos
- **ID:** INC-2026-24
- **Ticket asociado:** [INC-015](../tickets/pendients/INC-015.md)
- **Fecha:** 2026-12-24
- **Equipo:** `<EQUIPO_WINDOWS>` (Windows 10 Education, `10.0.19045.6456`)
- **Servicio afectado:** Escritorio remoto de Windows (RDP / `TermService`) sobre Tailscale
- **Severidad:** Media (P3 — 1 estación de trabajo, acceso remoto entrante interrumpido)
- **Anterior:** [INC-015](../tickets/pendients/INC-015.md)
- **Siguiente:** [RB-007](../runbooks/RB-007-restaurar-listener-rdp-termservice-windows.md)
- **Relacionados:** [Bitácora 2026-12-24](../shift-logs/2026-12-24.md), [Guía: Acceso remoto RDP entre Linux y Windows](../../docs/guides/acceso-remoto-rdp-linux-windows.md), [Herramienta: FreeRDP](../../tools/freerdp.md), [Guía: Tailscale](../../docs/guides/guia-tailscale.md)

## Resumen ejecutivo
Durante la ejecución de la guía de acceso remoto RDP (sentido Debian → Windows con FreeRDP sobre Tailscale), el equipo Windows no levantó el listener `rdp-tcp` en el puerto TCP `3389`. El diagnóstico reveló tres bloqueos encadenados: servicios dependientes (`SessionEnv`, `UmRdpService`) detenidos, almacén de certificados `Remote Desktop` vacío/certificado sin clave privada (`TSSecKeySet1`) y `TermService` en estado `RUNNING` pero colgado. Se restauró el servicio forzando su reinicio y limpiando el certificado inválido, se reinició el equipo y se validó el listener activo.

## Línea de tiempo
- **Apertura (2026-12-24)** — Fallo la conexión RDP desde Debian hacia Windows; se abre [INC-015](../tickets/pendients/INC-015.md).
- **Verificación de red** — Tailscale, firewall, `fEnableWinStation = 0x1` y `PortNumber = 3389` estaban correctos; el problema no era de conectividad ni de política RDP.
- **Diagnóstico de servicios** — `SessionEnv` y `UmRdpService` en `STOPPED` (código `1077`); `TermService` figuraba `RUNNING` pero no respondía a `net stop` ni aplicaba cambios en caliente.
- **Diagnóstico de certificados** — Almacén `Remote Desktop` vacío (`ERROR_FILE_NOT_FOUND`); al regenerarse el certificado, faltaba su clave privada `TSSecKeySet1` en `C:\ProgramData\Microsoft\Crypto\RSA\MachineKeys`.
- **Recuperación** — Habilitación/inicio de dependientes, `taskkill /F /PID <PID_DE_TERMSERVICE>`, eliminación del certificado roto con `certutil -delstore`, desactivación temporal de TLS/NLA para descartar bloqueo por certificado y reinicio completo del equipo.
- **Cierre** — `qwinsta` y `netstat -ano | findstr :3389` confirman `rdp-tcp` en `Listen` y `:3389` en `LISTENING`.

## Causa raíz (RCA)
> Los términos `TermService`, `SessionEnv`, `UmRdpService`, `rdp-tcp`, `TLS`, `NLA`, `certutil` y `qwinsta` están definidos en el [glosario](../../docs/glosario.md).

1. **Causa primaria (servicio colgado):** `TermService` quedó en un estado `RUNNING` no funcional, sin responder a `net stop` ni a cambios en caliente. En ese estado no pudo iniciar correctamente la pila RDP ni coordinar el arranque de sus dependientes `SessionEnv` y `UmRdpService` (`STOPPED`, `1077`). El disparador original del cuelgue no quedó determinado.
2. **Causa secundaria (certificado RDP inválido):** sin el ciclo normal de inicio de `TermService`/dependientes, el almacén `Remote Desktop` quedó vacío (`ERROR_FILE_NOT_FOUND`) y el certificado regenerado no asoció la clave privada `TSSecKeySet1`, impidiendo establecer la sesión TLS/NLA y, por lo tanto, la creación del listener `rdp-tcp`.

## Qué funcionó bien y qué falló
- **Qué funcionó bien:** el diagnóstico separó correctamente red (Tailscale/firewall), configuración RDP (`fEnableWinStation`, `PortNumber`), servicios y certificados; forzar el reinicio de `TermService` permitió que Windows regenerara certificado y clave y que los dependientes arrancaran.
- **Qué falló:** no existía un runbook específico para restaurar el listener RDP cuando `TermService` está colgado; además, la desactivación temporal de TLS/NLA quedó como pendiente de reforzamiento.

## Plan de acción
1. Documentar la recuperación paso a paso en [RB-007](../runbooks/RB-007-restaurar-listener-rdp-termservice-windows.md) (Responsable: Pablo — Completado: 2026-12-24).
2. Registrar la cadena y el pendiente de seguridad en [Bitácora 2026-12-24](../shift-logs/2026-12-24.md) (Responsable: Pablo — Completado: 2026-12-24).
3. Restaurar `SecurityLayer = 2` y `UserAuthentication = 1` una vez validada la conexión RDP y confirmar que el listener permanece activo tras el reinicio (Responsable: Pablo — Pendiente).
