# Flujo: GLPI — Access denied en base de datos durante instalación

## Metadatos
- **Tipo:** Reactivo / Incidente (despliegue)
- **Estado:** Cerrado
- **Servicio:** GLPI + MariaDB 10.11 en Docker (`glpi-app` / `glpi-db`, `/opt/glpi`)
- **Fecha:** 2026-12-15
- **Disparador:** Error en Paso 3 del instalador web de GLPI: `Access denied for user 'glpiuser'@'%' to database 'test0'`
- **Cadena (Anterior/Siguiente):**
  1. [INC-013](../ops/tickets/pendients/INC-013.md) — ticket / reporte inicial
  2. [INC-2026-15](../ops/incidents/inc-2026-15-glpi-db-access-denied.md) — post-mortem / RCA
  3. [RB-005](../ops/runbooks/RB-005-error-permisos-bd-glpi.md) — runbook de resolución
  4. [Shift-log 2026-12-15](../ops/shift-logs/2026-12-15.md) — cierre operativo del turno
- **Documentación relacionada:** [Guía: Despliegue de GLPI con Docker Compose](../docs/guides/despliegue-de-glpi-con-docker-compose.md), [ITSM, ITIL y Gestión de Tickets](../docs/modulo1/08-itsm-itil-y-tickets.md)

## Resumen
Durante la inicialización web de GLPI se intentó crear/usar una base distinta a la provisionada por MariaDB (`${MYSQL_DATABASE}`), pero el usuario `glpiuser` solo tiene privilegios sobre esa base. Se resolvió seleccionando la base existente en el asistente, se documentó la causa raíz y se dejó un runbook preventivo.

## Flujo dinámico (resolución)

1. **Detección / reporte** — El instalador web falla en Paso 3 con `Access denied ... to database 'test0'` y se abre ticket.  
   *Evidencia:* [INC-013](../ops/tickets/pendients/INC-013.md).
2. **Diagnóstico** — Se confirma que `glpi-db` y `glpi-app` están `Up/healthy`; se revisa `.env` y se verifican en MariaDB las bases/permisos (`SHOW DATABASES; SHOW GRANTS FOR 'glpiuser'@'%'`). Se identifica que `glpiuser` no tiene `CREATE DATABASE` global.  
   *Evidencia:* [INC-2026-15](../ops/incidents/inc-2026-15-glpi-db-access-denied.md), [RB-005](../ops/runbooks/RB-005-error-permisos-bd-glpi.md) (verificaciones previas).
3. **Contención / corrección** — En el asistente web se vuelve al Paso 3 y se selecciona la base **existente** (`${MYSQL_DATABASE}` / `glpidb`) en lugar de crear una nueva. (Alternativa: crear base y otorgar grants manualmente desde `root` en MariaDB).  
   *Evidencia:* [RB-005](../ops/runbooks/RB-005-error-permisos-bd-glpi.md) (pasos de ejecución).
4. **Validación** — Se confirma la creación de `config_db.php` en el volumen `glpi_files`, existencia de tablas GLPI (`glpi_configs`) y carga del login sin redirección a `install/install.php`.  
   *Evidencia:* [RB-005](../ops/runbooks/RB-005-error-permisos-bd-glpi.md) (validación), [INC-2026-15](../ops/incidents/inc-2026-15-glpi-db-access-denied.md).
5. **Cierre / hardening y documentación** — Se elimina `install/install.php`, se registra la intervención y se deja trazabilidad completa (ticket + RCA + runbook + bitácora) con referencia a la guía de despliegue.  
   *Evidencia:* [Shift-log 2026-12-15](../ops/shift-logs/2026-12-15.md), [INC-013](../ops/tickets/pendients/INC-013.md) (cierre).

## Diagrama

```mermaid
flowchart LR
  T["INC-013<br/>Ticket"] --> I["INC-2026-15<br/>Post-mortem / RCA"]
  I --> R["RB-005<br/>Runbook"]
  R --> L["Shift-log 2026-12-15<br/>Cierre de turno"]

  L -. relacionado .-> G["Guide: despliegue GLPI<br/>Docker Compose"]
  L -. relacionado .-> D["docs/modulo1/08-itsm-itil-y-tickets.md<br/>GLPI como herramienta ITSM"]
  I -. relacionado .-> G
  R -. relacionado .-> G
```

## Lecciones / puntos de control
- En despliegues con MariaDB Docker, usar siempre la base creada por `MYSQL_DATABASE`; el usuario de app no tiene privilegios globales para crear otras bases.
- Antes de continuar el Paso 3 del instalador, verificar `MYSQL_DATABASE/MYSQL_USER` en `.env` y permisos en `glpi-db`.
- Todo despliegue debe cerrar con: `config_db.php` presente, login funcional y `install/install.php` eliminado.
