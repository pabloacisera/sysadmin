# SOP-002: Despliegue de Servicio Systemd a Nivel de Sistema (Root)

## Metadatos
* **ID / Caso:** `SOP-002` · `systemd-root` / `vscodium-web` (Flujo Diseño → Estandarización)
* **Anterior:** N/A (procedimiento estándar extraído del diseño en `self-hosting-web-services.md`)
* **Siguiente:** Exposición vía proxy inverso HTTPS y registro en bitácora del turno
* **Relacionados:** [Guía: Auto-hospedaje de servicios web en Debian](../../docs/guides/self-hosting-web-services.md), [`SOP-003`: Creación de servicio Systemd a nivel de usuario](./SOP-003-despliegue-servicio-user.md), [Bitácora `2026-12-13`](../shift-logs/2026-12-13.md)

---

**Propósito y alcance**
* Estandarizar la creación, habilitación y control de servicios en segundo plano gestionados por el sistema operativo en Debian (`/etc/systemd/system/`) para aplicaciones web o daemons sin interfaz gráfica (ej. `codium-server`).

**Prerrequisitos**
* Acceso con privilegios `sudo` en el servidor Debian.
* Binario de la aplicación instalado en `/opt/<aplicacion>/` y enlazado en `/usr/local/bin/`.
* Usuario de sistema sin privilegios definido para ejecutar el proceso (`User=pablo-srv`) evitando correr el binario como `root`.

**Procedimiento estándar**
1. **Crear el archivo de unidad en `/etc/systemd/system/`:** Definir ruta de trabajo, usuario de ejecución, binding de red local (`127.0.0.1`) y política de reinicio ante fallos:
   ```bash
   sudo tee /etc/systemd/system/vscodium-web.service > /dev/null << 'EOF'
   [Unit]
   Description=VSCodium Web Host Server
   After=network.target

   [Service]
   Type=simple
   User=pablo-srv
   WorkingDirectory=/home/pablo-srv
   ExecStart=/opt/vscodium-web/bin/codium-server --host 127.0.0.1 --port 8088 --without-connection-token
   Restart=on-failure
   RestartSec=5

   [Install]
   WantedBy=multi-user.target
   EOF
   ```
2. **Recargar la configuración de `systemd`:**
   ```bash
   sudo systemctl daemon-reload
   ```
3. **Habilitar el arranque con el sistema e iniciar el servicio:**
   ```bash
   sudo systemctl enable --now vscodium-web.service
   ```
4. **Inspeccionar el estado del servicio:**
   ```bash
   sudo systemctl status vscodium-web.service
   ```

**Criterios de cierre / Auditoría**
* Confirmar que `systemctl is-active vscodium-web.service` devuelva `active` y `systemctl is-enabled vscodium-web.service` devuelva `enabled`.
* Verificar mediante `ss -tulpn | grep 8088` que el servicio escuche exclusivamente en `127.0.0.1` antes de exponerlo vía proxy inverso.
