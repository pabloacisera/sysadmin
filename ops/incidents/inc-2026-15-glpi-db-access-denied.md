# INC-2026-15: Bloqueo de instalación de GLPI por error Access Denied en base de datos MariaDB

## Metadatos
- **ID:** INC-2026-15
- **Ticket asociado:** [INC-013](../tickets/pendients/INC-013.md)
- **Fecha:** 2026-12-15
- **Duración total:** 15 minutos (09:20 – 09:35 UTC-3)
- **Servicio afectado:** Stack GLPI (`glpi-app` / `glpi-db`)
- **Severidad:** Media (P3 — Entorno de despliegue)
- **Anterior:** [INC-013](../tickets/pendients/INC-013.md)
- **Siguiente:** [RB-005](../runbooks/RB-005-error-permisos-bd-glpi.md)
- **Relacionados:** [Despliegue de GLPI con Docker Compose](../../docs/guides/despliegue-de-glpi-con-docker-compose.md), [ITSM](../../docs/modulo1/08-itsm-itil-y-tickets.md)

## Resumen ejecutivo
Durante el aprovisionamiento inicial de GLPI (`diouxx/glpi:latest`) sobre MariaDB 10.11 (`glpi-db`), el asistente de instalación web falló en el Paso 3 con el mensaje `Access denied for user 'glpiuser'@'%' to database 'test0'`. El servicio quedó bloqueado en la pantalla de instalación hasta que se corrigió la selección de la base de datos existente en el asistente y se verificaron los permisos del usuario en MariaDB.

## Línea de tiempo
- **09:20** — Se levanta el stack en `/opt/glpi/docker-compose.yml` y se accede al instalador web en `http://localhost:8089/install/install.php`.
- **09:23** — Se completan los datos de conexión al servidor `glpi-db` con el usuario `glpiuser`.
- **09:25** — En el Paso 3 (*Inicialización de la base de datos*), el instalador intenta crear/usar la base `test0` y arroja `Access denied for user 'glpiuser'@'%' to database 'test0'`.
- **09:28** — Se abre [INC-013](../tickets/pendients/INC-013.md) y se inspeccionan los permisos y bases de datos existentes dentro del contenedor `glpi-db`.
- **09:32** — Se selecciona la base de datos precreada por `${MYSQL_DATABASE}` en el asistente web y se ejecutan los scripts de creación de tablas de GLPI.
- **09:35** — Finaliza la inicialización, se verifica la creación de `config_db.php` en el volumen persistente `glpi_files` y se elimina `install.php`.

## Causa raíz (RCA)
La imagen oficial `mariadb:10.11`, al recibir las variables `MYSQL_DATABASE`, `MYSQL_USER` y `MYSQL_PASSWORD`, crea automáticamente una única base de datos y ejecuta internamente `GRANT ALL PRIVILEGES ON <MYSQL_DATABASE>.* TO '<MYSQL_USER>'@'%'`. Por diseño de mínimo privilegio, dicho usuario **no tiene permisos globales (`CREATE DATABASE` ni `ALL PRIVILEGES ON *.*`)** sobre otros esquemas como `test0`.

Al seleccionar en el Paso 3 del instalador web de GLPI la opción *"Crear una nueva base de datos"* (o ingresar un nombre distinto al declarado en `.env`), GLPI intentó ejecutar `CREATE DATABASE test0`, acción rechazada por el motor MariaDB.

## Qué funcionó bien y qué falló
- **Qué funcionó bien:** El aislamiento de red (`glpi-net`), el `healthcheck` de MariaDB y la persistencia del volumen `glpi_files` operaron correctamente desde el primer arranque.
- **Qué falló:** Falta de verificación previa del nombre exacto de `${MYSQL_DATABASE}` antes de avanzar en el Paso 3 del instalador web y ausencia de un procedimiento rápido documentado para errores de permisos en MariaDB durante despliegues Docker.

## Plan de acción
1. Documentar el procedimiento táctico de diagnóstico y resolución rápida en [RB-005](../runbooks/RB-005-error-permisos-bd-glpi.md) (Responsable: Pablo — Completado: 2026-12-15).
2. Actualizar la referencia de despliegue en [despliegue-de-glpi-con-docker-compose.md](../../docs/guides/despliegue-de-glpi-con-docker-compose.md) aclarando que en el Paso 3 debe elegirse la base existente `${MYSQL_DATABASE}` y nunca crear una nueva con `glpiuser` (Responsable: Pablo — Fecha límite: 2026-12-16).