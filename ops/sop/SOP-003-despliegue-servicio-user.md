# SOP-003: Creación de Servicio Systemd a Nivel de Usuario (`systemd --user`)

## Metadatos
* **ID / Caso:** `SOP-003` · `input-leap` / `systemd-user` (Flujo Exploratorio)
* **Anterior:** [`RB-004`: Instalación manual de Input Leap desde Tarball](../runbooks/RB-004-instalacion-input-leap-tarball.md)
* **Siguiente:** Configuración del cliente según SO — [`SOP-004` (Windows)](./SOP-004-cliente-input-leap-windows.md) / [`SOP-007` (Linux)](./SOP-007-cliente-input-leap-linux.md)
* **Relacionados:** [`SOP-002`: Despliegue de servicio Systemd a nivel de sistema (Root)](./SOP-002-despliegue-servicio-root.md), [`SOP-007`: Cliente Input Leap en Linux](./SOP-007-cliente-input-leap-linux.md), [Bitácora `2026-12-13`](../shift-logs/2026-12-13.md), [Flujo: Input Leap](../../flow/input-leap-deployment.md)

---

**Propósito y alcance**
* Estandarizar la configuración y habilitación de servicios en segundo plano vinculados a la sesión gráfica del usuario en Debian (aplicaciones que requieren acceso al servidor gráfico `DISPLAY` o `WAYLAND_DISPLAY`, como el servidor KVM `input-leaps`).

**Prerrequisitos**
* Binario instalado y accesible en `/usr/local/bin/` (ej. `/usr/local/bin/input-leaps`).
* Archivo de configuración persistente de topología creado previamente desde la interfaz gráfica o copiado desde `/tmp/InputLeap.*` hacia `/home/pablo-srv/.config/InputLeap/server.conf` (con la pantalla cliente declarada).
* Sesión de usuario activa en entorno gráfico (sin necesidad de privilegios `root` para la gestión de la unidad).

**Procedimiento estándar**
1. **Crear el directorio de unidades de usuario:** Asegurar la existencia de la ruta local de `systemd`:
   ```bash
   mkdir -p ~/.config/systemd/user
   ```
2. **Definir el archivo de unidad (`.service`):** Crear el archivo declarando la dependencia de sesión gráfica (`graphical-session.target`), la variable `DISPLAY` y el comando de ejecución en primer plano (`-f`) sin cifrado SSL (`--disable-crypto`):
   ```bash
   tee ~/.config/systemd/user/input-leap-server.service > /dev/null << 'EOF'
   [Unit]
   Description=Input Leap KVM Server (User Session)
   After=default.target
   
   [Service]
   Type=simple
   Environment="DISPLAY=:0"
   Environment="XAUTHORITY=/home/pablo-srv/.Xauthority"
   ExecStartPre=/bin/sh -c 'until xset q >/dev/null 2>&1; do sleep 1; done'
   ExecStart=/usr/local/bin/input-leaps -f --disable-crypto --config /home/pablo-srv/.config/InputLeap/server.conf
   Restart=always
   RestartSec=3
   
   [Install]
   WantedBy=default.target
   EOF
   ```
3. **Recargar el demonio de usuario y habilitar el arranque automático:**
   ```bash
   systemctl --user daemon-reload
   systemctl --user enable --now input-leap-server.service
   ```
4. **Verificar estado y registros de ejecución:**
   ```bash
   systemctl --user status input-leap-server.service
   journalctl --user -u input-leap-server.service -n 20 --no-pager
   ```

**Criterios de cierre / Auditoría**
* Confirmar que `systemctl --user is-active input-leap-server.service` devuelva `active` y que `systemctl --user is-enabled input-leap-server.service` devuelva `enabled`.
* Validar que el puerto de escucha TCP (`24800` por defecto en Input Leap) esté activo mediante `ss -tulpn | grep input-leaps`.
