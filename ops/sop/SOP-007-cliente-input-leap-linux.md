# SOP-007: Configuración y persistencia de cliente Input Leap en Linux (systemd --user)

## Metadatos
* **ID / Caso:** `SOP-007` · `input-leap` (Flujo Exploratorio)
* **Alcance:** Estaciones cliente Linux (Debian) que ejecutan `input-leapc` conectadas a un servidor KVM Input Leap (`input-leaps`)
* **Anterior:** [`SOP-003`: Creación de servicio Systemd a nivel de usuario](../sop/SOP-003-despliegue-servicio-user.md)
* **Siguiente:** [Bitácora `2026-12-13`](../shift-logs/2026-12-13.md)
* **Relacionados:** [`SOP-004`: Configuración y persistencia de cliente Input Leap en Windows](./SOP-004-cliente-input-leap-windows.md), [`RB-004`: Instalación manual de Input Leap desde Tarball](../runbooks/RB-004-instalacion-input-leap-tarball.md), [Flujo: Input Leap](../../flow/input-leap-deployment.md)

---

## Propósito y alcance
* Estandarizar la conexión de un cliente **Input Leap** en Linux (Debian) hacia el servidor KVM y asegurar su arranque automático en la sesión gráfica del usuario mediante `systemd --user`.
* **Nota de arquitectura (por qué no `server.conf` ni el `[General]` de la GUI):** el binario cliente `input-leapc` **no** lee `server.conf` (eso lo usa el servidor `input-leaps` con `--config`) ni el archivo `~/.config/InputLeap/InputLeap.conf` de la interfaz gráfica. Todos los parámetros se pasan por línea de comandos (`--name <pantalla>` y la IP/host del servidor). Por eso “convertir el cliente configurado en la GUI a servicio” equivale a trasladar esos datos a un `ExecStart` de `systemd --user` (mismo modelo que `SOP-003` para el servidor y `SOP-004` Opción A para Windows).

## Prerrequisitos
* Servidor Input Leap activo en Linux siguiendo [`SOP-003`](../sop/SOP-003-despliegue-servicio-user.md) (escuchando en TCP `24800`).
* Pantalla cliente declarada en la topología del servidor (`~/.config/InputLeap/server.conf`) con su nombre **exacto** (ej. el hostname de la laptop cliente).
* Binario `input-leapc` instalado y accesible (ej. `/usr/local/bin/input-leapc`; ver [`RB-004`](../runbooks/RB-004-instalacion-input-leap-tarball.md)).
* Conectividad de red hacia el servidor (IP/hostname y puerto `24800` alcanzables).
* Sesión gráfica de usuario activa (sin privilegios `root` para gestionar la unidad).

## Procedimiento estándar

> **Importante antes de automatizar:** cerrar la GUI de Input Leap en la laptop cliente para evitar dos clientes conectando al servidor a la vez. Si la GUI tenía autoinicio activado, desactivarlo.

1. **Confirmar el binario cliente:**
   ```bash
   command -v input-leapc
   # esperado: /usr/local/bin/input-leapc
   ```

2. **Obtener los datos que el servicio necesita (nombre de pantalla e IP del servidor):**
   * El nombre de pantalla de ESTA máquina debe coincidir con el declarado en `server.conf` del servidor. Como referencia, la GUI lo guarda en `screenName`:
     ```bash
     grep -E 'screenName|cryptoEnabled' ~/.config/InputLeap/InputLeap.conf
     ```
   * La IP/hostname es la del equipo que ejecuta `input-leaps` (servidor).

3. **Probar la conexión manualmente (antes de crear el servicio):**
   ```bash
   /usr/local/bin/input-leapc -f --disable-crypto --name <NOMBRE_PANTALLA> <IP_DEL_SERVIDOR>
   ```
   * Si conecta, detener con `Ctrl+C`.
   * Si el servidor usa SSL/crypto, quitar `--disable-crypto` (debe coincidir con el servidor). Si el nombre de pantalla coincide con el hostname, `--name` puede omitirse; se recomienda declararlo explícitamente para evitar ambigüedad.

4. **Crear el directorio de unidades de usuario:**
   ```bash
   mkdir -p ~/.config/systemd/user
   ```

5. **Definir el archivo de unidad (`.service`):** (reemplazar `<NOMBRE_PANTALLA>` e `<IP_DEL_SERVIDOR>`; usar ruta absoluta en `XAUTHORITY`/binario)
   ```bash
   tee ~/.config/systemd/user/input-leap-client.service > /dev/null << 'EOF'
   [Unit]
   Description=Input Leap KVM Client (User Session)
   After=default.target

   [Service]
   Type=simple
   Environment="DISPLAY=:0"
   Environment="XAUTHORITY=%h/.Xauthority"
   ExecStartPre=/bin/sh -c 'until xset q >/dev/null 2>&1; do sleep 1; done'
   ExecStart=/usr/local/bin/input-leapc -f --disable-crypto --name <NOMBRE_PANTALLA> <IP_DEL_SERVIDOR>
   Restart=always
   RestartSec=3

   [Install]
   WantedBy=default.target
   EOF
   ```
   * Editar los placeholders reales antes de habilitar:
     ```bash
     nano ~/.config/systemd/user/input-leap-client.service
     ```

6. **Recargar el demonio de usuario y habilitar el arranque automático:**
   ```bash
   systemctl --user daemon-reload
   systemctl --user enable --now input-leap-client.service
   ```

7. **Verificar estado y registros de ejecución:**
   ```bash
   systemctl --user status input-leap-client.service --no-pager
   journalctl --user -u input-leap-client.service -n 30 --no-pager
   ```

## Criterios de cierre / Auditoría
* `systemctl --user is-active input-leap-client.service` devuelve `active` y `systemctl --user is-enabled input-leap-client.service` devuelve `enabled`.
* `journalctl --user -u input-leap-client.service -n 30 --no-pager` muestra conexión establecida (sin bucle de reconexión por nombre/crypto/red).
* **En el servidor:** `journalctl --user -u input-leap-server.service -n 20 --no-pager` registra la conexión entrante del cliente (`client "<NOMBRE_PANTALLA>" has connected` / `accepted client`).
* **Prueba funcional:** el cursor y el teclado pasan fluidamente entre el servidor y la pantalla cliente Linux.

## Reversión (Rollback)
* Deshabilitar y eliminar la unidad de usuario:
  ```bash
  systemctl --user disable --now input-leap-client.service
  rm -f ~/.config/systemd/user/input-leap-client.service
  systemctl --user daemon-reload
  ```
* (Opcional) volver a usar la GUI `input-leap` en modo Client si se prefiere operación manual.
