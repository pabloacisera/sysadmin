# Flujos operativos

Esta carpeta agrupa los **flujos de trazabilidad** del repositorio: cada archivo describe el recorrido real de documentos (`ticket/INC` → `incidente`/`RCA` → `runbook`/`SOP` → `bitácora`) que se usó para resolver un problema o completar una intervención.

## Convención

- **Un archivo por flujo** (`kebab-case`), con nombre descriptivo del caso/servicio.
- Cada flujo contiene:
  - **Metadatos**: tipo, estado, servicio, fecha y artefactos de la cadena.
  - **Flujo dinámico**: pasos en orden real (detección → diagnóstico → contención/fix → validación → cierre/documentación), indicando el documento que respalda cada paso.
  - **Diagrama (Mermaid)**: nodos = artefactos reales del repo; flecha sólida = secuencia `Anterior/Siguiente`; flecha punteada = relación/contexto.
- El flujo **no duplica** el contenido técnico: lo indexa y muestra cómo se conectan los artefactos en `ops/`, `docs/` y `tools/`.
- Cuando exista una cadena `Anterior/Siguiente` entre documentos, debe ser consistente con los metadatos de esos documentos (ver `ESTRUCTURA.md`, regla 10).

## Flujos registrados

| Flujo | Tipo | Cadena principal | Estado |
|---|---|---|---|
| [GLPI — Access denied en base de datos durante instalación](./glpi-db-access-denied.md) | Reactivo / Incidente | `INC-013` → `INC-2026-15` → `RB-005` → `Shift-log 2026-12-15` | Cerrado |
| [Audio Realtek ALC887 — sin salida tras arranque en frío](./audio-alc887-pulseaudio.md) | Reactivo / Incidente | `INC-012` → `INC-2026-12` → `RB-002` → `Shift-log 2026-12-12` | Pendiente de validación (reinicio en frío) |
| [Input Leap — despliegue server Linux + cliente (Windows/Linux)](./input-leap-deployment.md) | Planificado / Despliegue | `RB-004` → `SOP-003` → (`SOP-004` Windows / `SOP-007` Linux) → `Shift-log 2026-12-13` | En validación operativa |
| [Samba SMB — unidades fantasma en Windows tras reinicio sin credenciales persistentes](./samba-smb-windows-ghost-drives.md) | Reactivo / Incidente | `INC-014` → `INC-2026-20` → `RB-006` → `Shift-log 2026-12-20` | Cerrado |
| [Acceso remoto RDP entre Linux y Windows (hotspot → Tailscale)](./rdp-acceso-remoto-hotspot-tailscale.md) | Planificado / Laboratorio | `tools/xrdp.md` + `tools/freerdp.md` → `guia-tailscale.md` → `guía RDP` → validación | Documentado |
| [RDP — Windows no crea el listener `rdp-tcp` (`TermService` colgado)](./rdp-term-service-listener-windows.md) | Reactivo / Incidente | `INC-015` → `INC-2026-24` → `RB-007` → `Shift-log 2026-12-24` | Cerrado (pendiente TLS/NLA) |
