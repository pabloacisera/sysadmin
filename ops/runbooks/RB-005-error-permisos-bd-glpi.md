# RB-005: Resolución de error Access Denied en base de datos durante instalación de GLPI

## Metadatos
- **ID:** RB-005
- **Caso / Tema:** Error de permisos de usuario MariaDB al inicializar GLPI en Docker
- **Servicio afectado:** `glpi-app` / `glpi-db`
- **Severidad:** Media
- **Tiempo estimado:** 5 minutos
- **Permisos:** Usuario con acceso al grupo `docker` o `root` en el host
- **Anterior:** [INC-2026-15](../incidents/inc-2026-15-glpi-db-access-denied.md)
- **Siguiente:** [Bitácora 2026-12-15](../shift-logs/2026-12-15.md)
- **Relacionados:** [INC-013](../tickets/pendients/INC-013.md), [Despliegue de GLPI con Docker Compose](../../docs/guides/despliegue_de_glpi_con_docker_compose.md)

## Disparador
El asistente web de instalación de GLPI (`install/install.php`) falla en el **Paso 3: Inicialización de la base de datos** con el mensaje:
`¡Error al crear la base de datos! El servidor respondió: Access denied for user '<usuario>'@'%' to database '<nombre_bd>'`

## Verificaciones previas
1. Confirmar que ambos contenedores (`glpi-app` y `glpi-db`) estén activos y saludables:
```bash
docker ps --filter "name=glpi-"
```

2. Consultar las variables de entorno definidas en `/opt/glpi/.env` (sin exponer contraseñas en logs) para confirmar el nombre exacto de la base y usuario provisionados:
```bash
grep -E "^(MYSQL_DATABASE|MYSQL_USER)=" /opt/glpi/.env
```

3. Verificar dentro del contenedor `glpi-db` qué bases de datos existen y qué privilegios tiene el usuario de aplicación:
```bash
docker exec -it glpi-db mariadb -u root -p -e "SHOW DATABASES; SHOW GRANTS FOR 'glpiuser'@'%';"
```
*(Resultado esperado: debe aparecer la base definida en `MYSQL_DATABASE` con `GRANT ALL PRIVILEGES ON \`<MYSQL_DATABASE>\`.* TO 'glpiuser'@'%'`)*.

## Pasos de ejecución
1. **Caso A — La base de datos existe pero se intentó crear una nueva (ej. `test0`) en el instalador web:**
   - En el navegador, hacer clic en **Volver** en la pantalla de error de GLPI.
   - Verificar que el servidor SQL sea `glpi-db` y el usuario coincida con `MYSQL_USER`.
   - En el Paso 3, marcar el botón de selección **"Seleccionar una base de datos existente"** y elegir la base que coincide con `MYSQL_DATABASE` (no usar el campo *"Crear una nueva base de datos"*).
   - Hacer clic en **Continuar** para inicializar las tablas.

2. **Caso B — La base de datos no existe o el usuario perdió privilegios sobre ella:**
   - Crear manualmente la base con cotejamiento `utf8mb4_unicode_ci` y asignar los permisos al usuario de aplicación:
```bash
docker exec -it glpi-db mariadb -u root -p -e "
CREATE DATABASE IF NOT EXISTS glpi CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
GRANT ALL PRIVILEGES ON glpi.* TO 'glpiuser'@'%';
FLUSH PRIVILEGES;"
```
   - Repetir el Paso 1 en el navegador seleccionando la base `glpi`.

3. **Limpieza post-instalación (obligatoria):**
   - Una vez finalizado el asistente e iniciada la sesión administrativa, eliminar el archivo instalador dentro del contenedor:
```bash
docker exec -it glpi-app rm -f /var/www/html/glpi/install/install.php
```

## Validación
1. Comprobar que el archivo de configuración de base de datos se generó en el volumen persistente:
```bash
docker exec -it glpi-app ls -la /var/www/html/glpi/config/config_db.php
```
2. Verificar que la base de datos contiene las tablas de GLPI (`glpi_configs`, `glpi_users`, etc.):
```bash
docker exec -it glpi-db mariadb -u root -p -e "USE glpi; SHOW TABLES LIKE 'glpi_configs';"
```
3. Acceder a la URL del servicio (`http://localhost:8089`) y confirmar que carga directamente el formulario de login de GLPI sin redirigir a `install/install.php`.

## Rollback
Si la inicialización de tablas queda corrupta o a medio terminar:
```bash
docker exec -it glpi-db mariadb -u root -p -e "DROP DATABASE IF EXISTS glpi; CREATE DATABASE glpi CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci; GRANT ALL PRIVILEGES ON glpi.* TO 'glpiuser'@'%'; FLUSH PRIVILEGES;"
docker exec -it glpi-app rm -f /var/www/html/glpi/config/config_db.php
```
Luego recargar `install/install.php` para reiniciar el asistente limpio.

## Problemas conocidos
- **Confusión entre crear base vs. seleccionar existente:** La imagen `diouxx/glpi` no autoinstala la base de datos desde variables de entorno; el usuario creado por `mariadb:10.11` solo tiene permisos sobre `MYSQL_DATABASE`, por lo que intentar crear otra base desde la interfaz web siempre fallará con `Access denied`.