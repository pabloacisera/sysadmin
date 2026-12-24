# Flujo: RDP — Windows no crea el listener `rdp-tcp` (`TermService` colgado)

## Metadatos
- **Tipo:** Reactivo / Incidente (servidor RDP en Windows)
- **Estado:** Cerrado (con pendiente de restauración de TLS/NLA)
- **Servicio:** Escritorio remoto de Windows (`TermService`, `SessionEnv`, `UmRdpService`) consumido desde Debian (FreeRDP) sobre Tailscale
- **Fecha:** 2026-12-24
- **Disparador:** Falló la conexión RDP entrante a Windows durante la ejecución de la guía de acceso remoto; no existía listener `rdp-tcp` ni puerto `3389` en `LISTENING`
- **Cadena (Anterior/Siguiente):**
  1. [INC-015](../ops/tickets/pendients/INC-015.md) — ticket / reporte inicial
  2. [INC-2026-24](../ops/incidents/inc-2026-24-rdp-term-service-listener-windows.md) — post-mortem / RCA
  3. [RB-007](../ops/runbooks/RB-007-restaurar-listener-rdp-termservice-windows.md) — runbook de restauración del listener RDP
  4. [Bitácora 2026-12-24](../ops/shift-logs/2026-12-24.md) — cierre operativo del turno
- **Documentación relacionada:** [Guía: Acceso remoto RDP entre Linux y Windows](../docs/guides/acceso-remoto-rdp-linux-windows.md), [Herramienta: FreeRDP](../tools/freerdp.md), [Guía: Tailscale](../docs/guides/guia-tailscale.md), [Flujo: Acceso remoto RDP (hotspot → Tailscale)](./rdp-acceso-remoto-hotspot-tailscale.md)

## Resumen
Al ejecutar el laboratorio RDP en el sentido Debian → Windows, el equipo Windows no levantó el listener `rdp-tcp` en `3389`. El diagnóstico separó red/configuración (correctas) de servicios y certificados: `SessionEnv` y `UmRdpService` estaban detenidos, el almacén `Remote Desktop` estaba vacío y `TermService` estaba colgado pese a figurar `RUNNING`. Se forzó su reinicio, se eliminó el certificado sin clave privada `TSSecKeySet1`, se reinició el equipo y se validó el listener. Queda pendiente restaurar `SecurityLayer`/`UserAuthentication` tras el diagnóstico temporal.

## Flujo dinámico (resolución)

1. **Detección / reporte** — Falla la conexión desde Debian con `xfreerdp3`; no hay `rdp-tcp` ni `3389` en `LISTENING`.  
   *Evidencia:* [INC-015](../ops/tickets/pendients/INC-015.md).
2. **Diagnóstico** — Tailscale/firewall/`fEnableWinStation`/`PortNumber` correctos; `SessionEnv` y `UmRdpService` `STOPPED` (`1077`), almacén `Remote Desktop` vacío y `TermService` `RUNNING` pero colgado.  
   *Evidencia:* [INC-2026-24](../ops/incidents/inc-2026-24-rdp-term-service-listener-windows.md).
3. **Contención / corrección** — `sc config` + `net start` de dependientes, `taskkill /F /PID <PID_DE_TERMSERVICE>`, `certutil -delstore` del certificado roto, diagnóstico temporal de TLS/NLA y reinicio completo.  
   *Evidencia:* [RB-007](../ops/runbooks/RB-007-restaurar-listener-rdp-termservice-windows.md).
4. **Validación y cierre** — `qwinsta` (`rdp-tcp` `Listen`) y `netstat -ano | findstr :3389` (`LISTENING`); se registra el pendiente de reforzar TLS/NLA.  
   *Evidencia:* [Bitácora 2026-12-24](../ops/shift-logs/2026-12-24.md), [INC-015](../ops/tickets/pendients/INC-015.md).

## Diagrama

```mermaid
flowchart LR
  T["INC-015<br/>Ticket"] --> I["INC-2026-24<br/>Post-mortem / RCA"]
  I --> R["RB-007<br/>Restaurar listener rdp-tcp"]
  R --> L["Bitácora 2026-12-24<br/>Cierre / pendientes"]

  R -. diagnóstico temporal .-> P["Restaurar SecurityLayer=2<br/>y UserAuthentication=1"]
  I -. contexto .-> G["docs/guides/acceso-remoto-rdp-linux-windows.md"]
  R -. contexto .-> F["tools/freerdp.md<br/>xfreerdp3"]
  G -. mismo laboratorio .-> FL["flow/rdp-acceso-remoto-hotspot-tailscale.md"]
```

## Lecciones / puntos de control
- Ante un fallo RDP entrante, separar primero red/Tailscale/firewall y políticas (`fEnableWinStation`, `PortNumber`) de servicios (`TermService`, `SessionEnv`, `UmRdpService`) y certificados (`Remote Desktop`, `TSSecKeySet1`).
- `TermService` en `RUNNING` no garantiza que esté funcional: si no responde a `net stop`, hay que liberar el PID con `taskkill /F` y reiniciar.
- Un certificado RDP sin clave privada impide TLS/NLA; borrarlo y reiniciar permite que Windows lo regenere correctamente.
- Toda desactivación temporal de TLS/NLA debe registrarse y revertirse antes de cerrar el incidente (ver pendiente en [Bitácora 2026-12-24](../ops/shift-logs/2026-12-24.md)).
