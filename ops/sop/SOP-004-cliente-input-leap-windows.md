# SOP-004: Configuración y Persistencia de Cliente Input Leap en Windows

## Metadatos
* **ID / Caso:** `SOP-004` · `input-leap` (Flujo Exploratorio)
* **Alcance:** Estaciones cliente Windows (`input-leapc.exe` / `input-leap.exe`) conectadas al servidor KVM Debian (`SOP-003`)
* **Anterior:** [`SOP-003`: Creación de servicio Systemd a nivel de usuario](../sop/SOP-003-despliegue-servicio-user.md)
* **Siguiente:** [Bitácora `2026-12-13`](../shift-logs/2026-12-13.md)
* **Relacionados:** [`SOP-007`: Cliente Input Leap en Linux (alternativa)](./SOP-007-cliente-input-leap-linux.md), [`RB-004`: Instalación manual de Input Leap desde Tarball](../runbooks/RB-004-instalacion-input-leap-tarball.md), [Flujo: Input Leap](../../flow/input-leap-deployment.md)

---

## Propósito y alcance
* Estandarizar el enlace del cliente **Input Leap** en Windows hacia el servidor KVM Debian y asegurar su arranque automático en la sesión gráfica del usuario.
* **Nota de arquitectura (por qué no un servicio `services.msc`):** al igual que en Debian se utiliza `systemd --user` (`SOP-003`) y no `root`, en Windows un servicio tradicional (`SYSTEM` / *Session 0*) queda aislado de la sesión interactiva del escritorio. Por eso la persistencia se configura **a nivel de sesión de usuario** (`-AtLogOn` o `shell:startup`), evitando colisiones de ventanas e instancias duplicadas.

## Prerrequisitos
* Servidor Input Leap activo en Debian siguiendo [`SOP-003`](../sop/SOP-003-despliegue-servicio-user.md) (escuchando en TCP `24800` con `--disable-crypto`).
* Pantalla cliente declarada en la topología del servidor (`/home/pablo-srv/.config/InputLeap/server.conf`) con su nombre exacto (ej. `DESKTOP-EBM8FEN`).
* Input Leap instalado en Windows (ruta habitual `C:\Program Files\InputLeap\` o `C:\Program Files\Input Leap\`).
* Regla de firewall en red privada/local permitiendo tráfico saliente/entrante TCP `24800` hacia la IP del servidor (`192.168.1.10` / `<IP_SERVIDOR_KVM>`).

## Procedimiento estándar

> **Importante antes de automatizar:** cerrar cualquier instancia manual de Input Leap abierta en Windows para evitar que dos procesos intenten conectarse al servidor simultáneamente.

Elegir **una** de las dos modalidades de persistencia según el perfil del equipo:

### Opción A: Ejecución en segundo plano sin ventana (Recomendada — equivalente a `SOP-003`)
Ejecuta el binario cliente `input-leapc.exe` automáticamente al iniciar sesión de usuario mediante el Programador de Tareas de Windows (PowerShell sin privilegios de Administrador):

1. **Registrar la tarea programada de usuario (`-AtLogOn`):**
   *(Si el nombre de pantalla en `server.conf` difiere del hostname de Windows, agregar `--name <SCREEN_NAME>` antes de la IP del servidor).*
   ```powershell
   $Accion = New-ScheduledTaskAction -Execute "C:\Program Files\InputLeap\input-leapc.exe" -Argument "-f --disable-crypto 192.168.1.10"
   $Desencadenador = New-ScheduledTaskTrigger -AtLogOn
   $Configuracion = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Seconds 0)
   Register-ScheduledTask -TaskName "InputLeapClient" -Action $Accion -Trigger $Desencadenador -Settings $Configuracion
   ```
2. **Iniciar la tarea inmediatamente sin reiniciar:**
   ```powershell
   Start-ScheduledTask -TaskName "InputLeapClient"
   ```

### Opción B: Interfaz gráfica minimizada en bandeja (`shell:startup`)
Útil si se requiere acceso visual rápido al estado de conexión y logs desde el ícono junto al reloj:

1. Abrir **Input Leap** en Windows, seleccionar modo **Client**, ingresar la IP del servidor (`192.168.1.10`) y confirmar el *Screen name* (`DESKTOP-EBM8FEN`).
2. Ir a **Input Leap → Change Settings**:
   * **Desactivar** *Enable SSL* (obligatorio mientras el servidor Debian ejecute `--disable-crypto`).
   * Marcar **Start on startup** y **Minimize to system tray** (o *Hide on startup*).
3. Presionar `Win + R`, ejecutar `shell:startup` y copiar un acceso directo a `C:\Program Files\InputLeap\input-leap.exe` en esa carpeta.

---

## Criterios de cierre / Auditoría
* **En Windows (Opción A):** `Get-ScheduledTask -TaskName "InputLeapClient"` devuelve `State: Running` (o `Ready` tras logon) y `Get-Process input-leapc` muestra el proceso activo.
* **En Debian (servidor):** `journalctl --user -u input-leap-server.service -n 20 --no-pager` registra la conexión entrante del cliente (`accepted client` / `client "DESKTOP-EBM8FEN" has connected`).
* **Prueba funcional:** el cursor y el teclado pasan fluidamente entre `PabloSRV` y la pantalla Windows `DESKTOP-EBM8FEN` en la dirección configurada.

## Reversión (Rollback)
* **Si se usó Opción A:**
  ```powershell
  Stop-ScheduledTask -TaskName "InputLeapClient"
  Unregister-ScheduledTask -TaskName "InputLeapClient" -Confirm:$false
  ```
* **Si se usó Opción B:** cerrar Input Leap desde la bandeja del sistema y eliminar el acceso directo de `shell:startup`.
