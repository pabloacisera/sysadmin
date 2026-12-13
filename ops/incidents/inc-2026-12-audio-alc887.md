# INC-2026-12: Pérdida total de salida de audio tras intervención en PulseAudio y bloqueo de dispositivo ALSA

## Metadatos
* **ID / Caso:** `INC-2026-12` · `audio-realtek-alc887` (Flujo Reactivo)
* **Fecha:** 2026-12-12 | **Duración:** 25 minutos | **Severidad:** Media | **Host afectado:** `PabloSRV` (Debian)
* **Impacto:** 100 % de pérdida de audio en sistema y aplicaciones de usuario (navegador web) durante la ventana de diagnóstico.
* **Anterior:** Ticket [`#INC-012`](../tickets/pendients/INC-012.md)
* **Siguiente:** [`RB-002`: Recuperación y fijación de salida de audio analógica](../runbooks/RB-002-audio-realtek-alc887.md)
* **Relacionados:** [Bitácora `2026-12-12`](../shift-logs/2026-12-12.md), [Guía: Resolver problemas de audio](../../docs/guides/audio-troubleshooting.md)

---

## Resumen Ejecutivo
Durante la resolución de un fallo conocido de inicialización en frío del chip de audio **Realtek ALC887-VD** (que requería desconectar y reconectar físicamente el conector trasero *Line Out* tras cada reinicio), se aplicaron modificaciones globales en `/etc/pulse/default.pa` y se ejecutó una prueba directa contra ALSA (`speaker-test`), provocando la caída del perfil de salida de PulseAudio y el silencio total del sistema hasta ejecutar la recuperación a nivel de usuario.

---

## Línea de Tiempo (2026-12-12)
* **16:05** — Se inicia diagnóstico por ausencia de audio tras arranque en frío en `PabloSRV` (Ticket `#INC-012`).
* **16:12** — Se comenta `module-switch-on-port-available` en `/etc/pulse/default.pa` y se ejecuta `speaker-test -c 2 -t wav -l 1` directamente sobre ALSA.
* **16:14** — El dispositivo de audio queda bloqueado; `pactl list sinks` deja de listar salidas activas y se pierde el sonido en todo el entorno.
* **16:26** — Se detecta conflicto de procesos duplicados (`Daemon already running. Ha fallado pa_pid_file_create()`) al intentar reiniciar PulseAudio manualmente mientras `systemd` intentaba levantarlo.
* **16:29** — Se purgan procesos huérfanos (`killall -9 pulseaudio`), se elimina caché corrupta (`~/.config/pulse/*.tdb`) y se reinicia `pulseaudio.service` vía `systemd --user`.
* **16:33** — Se desmutean los canales físicos en ALSA (`amixer -c 1`), se fija el puerto trasero (`analog-output-lineout`) mediante `~/.config/pulse/default.pa` con `.include` y se valida salida con `paplay`.
* **16:37** — Se redirigen los flujos de audio activos (`sink-inputs`) del navegador web. Servicio 100 % restaurado.

---

## Causa Raíz (RCA)
1. **Deshabilitación de detección de puertos:** Al comentar `module-switch-on-port-available` en `/etc/pulse/default.pa` y declarar `set-default-sink` antes de la carga de módulos `udev`, PulseAudio perdió la capacidad de activar automáticamente el perfil `output:analog-stereo` en la tarjeta `1` (`alsa_card.pci-0000_00_14.2`).
2. **Contención de hardware ALSA/PulseAudio:** El uso de `speaker-test` apuntando al dispositivo `default` de ALSA compitió directamente con el demonio `pulseaudio`, dejando los controles físicos (`Master`, `Front`, `Headphone`) en estado silenciado o sin perfil asignado.
3. **Gestión mixta de demonios:** Invocar `pulseaudio -k` y `pulseaudio --start` fuera de `systemd --user` generó colisión de archivos PID con el servicio gestionado por `user@1000.service`.

---

## Qué funcionó bien / Qué falló
* **Qué funcionó bien:** La inspección con `journalctl --user -u pulseaudio.service` y `amixer -c 1 scontrols` permitió aislar rápidamente el conflicto de PID y verificar que el hardware seguía reconocido por el kernel.
* **Qué falló:** Modificar archivos de configuración globales (`/etc/pulse/default.pa`) sin respaldo previo y validar salida con herramientas ALSA crudas (`speaker-test`) en lugar de clientes PulseAudio (`paplay`).

---

## Plan de Acción (Acciones Preventivas)
1. **Estandarizar configuración de audio a nivel de usuario:** Utilizar exclusivamente `~/.config/pulse/default.pa` heredando `/etc/pulse/default.pa` mediante `.include`. *(Estado: Completado — Responsable: Pablo — Fecha: 2026-12-12)*.
2. **Actualizar Runbook `RB-002`:** Prohibir explícitamente el uso de `speaker-test` y la edición de `/etc/pulse/default.pa`, reemplazándolos por `paplay` y gestión vía `systemctl --user`. *(Estado: Completado — Responsable: Pablo — Fecha: 2026-12-12)*.
3. **Verificación de arranque en frío:** Validar persistencia tras reinicio completo del host (`sudo reboot`). *(Estado: Pendiente — Responsable: Pablo — Fecha: 2026-12-12)*.
