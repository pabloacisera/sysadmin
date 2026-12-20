# Flujo: Samba SMB — unidades fantasma en Windows tras reinicio sin credenciales persistentes

## Metadatos
- **Tipo:** Reactivo / Incidente (cliente Windows + SMB)
- **Estado:** Cerrado
- **Servicio:** Recursos compartidos SMB (Samba) sobre Tailscale, consumidos desde Windows
- **Fecha:** 2026-12-20
- **Disparador:** Tras reinicio del cliente Windows, las unidades SMB no reconectan (credenciales no persistidas) y al remediar quedan unidades "fantasma" que no se pueden desconectar
- **Cadena (Anterior/Siguiente):**
  1. [INC-014](../ops/tickets/pendients/INC-014.md) — ticket / reporte inicial
  2. [INC-2026-20](../ops/incidents/inc-2026-20-samba-unidades-fantasma-windows.md) — post-mortem / RCA
  3. [RB-006](../ops/runbooks/RB-006-limpieza-unidades-smb-fantasma-windows.md) — runbook de limpieza de unidades fantasma
  4. [Shift-log 2026-12-20](../ops/shift-logs/2026-12-20.md) — cierre operativo del turno
- **Documentación relacionada:** [SOP-006](../ops/sop/SOP-006-mapeo-persistente-unidades-smb-windows.md) (prevención/mapeo persistente), [Guía: Instalación y configuración de Samba](../docs/guides/instalacion-samba.md), [Guía: Tailscale](../docs/guides/guia-tailscale.md)

## Resumen
Las unidades SMB mapeadas en Windows no se reconectaron tras reinicio porque las credenciales no se habían guardado con `cmdkey`. Se guardaron credenciales y se remapeó con persistencia, pero quedaron mapeos fantasma que no se podían desconectar por la UI/`net use`. Se resolvió purgando claves de Registro (Network/MountPoints2) y reiniciando `LanmanWorkstation` y `explorer.exe`. Se dejó SOP de mapeo persistente y runbook de limpieza.

## Flujo dinámico (resolución)

1. **Detección / reporte** — Tras reinicio del cliente Windows, las unidades SMB no reconectan; se abre ticket.  
   *Evidencia:* [INC-014](../ops/tickets/pendients/INC-014.md).
2. **Diagnóstico** — Se confirma ausencia de credenciales persistentes para el servidor (IP/DNS Tailscale). Causa primaria: no se usó `cmdkey`/persistencia; causa secundaria: estado inconsistente de mapeos en cliente.  
   *Evidencia:* [INC-2026-20](../ops/incidents/inc-2026-20-samba-unidades-fantasma-windows.md).
3. **Contención / corrección (autenticación)** — Se guardan credenciales con `cmdkey` (IP y DNS) y se remapean unidades con `net use ... /persistent:yes`.  
   *Evidencia:* [SOP-006](../ops/sop/SOP-006-mapeo-persistente-unidades-smb-windows.md), [INC-014](../ops/tickets/pendients/INC-014.md).
4. **Contención / corrección (fantasmas)** — Se eliminan mapeos fantasma purgando `HKU\*\Network` y `MountPoints2` del servidor, reiniciando `LanmanWorkstation` y `explorer.exe`.  
   *Evidencia:* [RB-006](../ops/runbooks/RB-006-limpieza-unidades-smb-fantasma-windows.md).
5. **Validación y cierre** — `net use`/Explorador sin unidades fantasma; unidades remapeadas accesibles y persistentes tras reinicio de sesión. Se registra trazabilidad completa.  
   *Evidencia:* [Shift-log 2026-12-20](../ops/shift-logs/2026-12-20.md), [INC-014](../ops/tickets/pendients/INC-014.md).

## Diagrama

```mermaid
flowchart LR
  T["INC-014<br/>Ticket"] --> I["INC-2026-20<br/>Post-mortem / RCA"]
  I --> R["RB-006<br/>Runbook limpieza fantasma"]
  R --> L["Shift-log 2026-12-20<br/>Cierre de turno"]

  I -. prevención .-> S["SOP-006<br/>Mapeo persistente SMB"]
  R -. remapeo .-> S
  S -. relacionado .-> G["Guide: instalacion-samba.md"]
  R -. relacionado .-> G
```

## Lecciones / puntos de control
- Guardar siempre credenciales con `cmdkey` antes de mapear unidades SMB persistentes en Windows.
- Usar IP y/o DNS de forma consistente (y aprovechar IP+DNS para evitar error 1219 con usuarios distintos).
- Si quedan unidades fantasma, no insistir solo con la UI: limpiar Registro/MountPoints2 y reiniciar `LanmanWorkstation` + Explorer (con precaución y ajuste de letras/patrón).
