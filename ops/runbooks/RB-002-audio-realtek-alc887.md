# RB-002: Recuperación y fijación de salida de audio analógica (Realtek ALC887-VD) en Debian

## Metadatos
* **ID / Caso:** `RB-002` · `audio-realtek-alc887` (Flujo Reactivo)
* **Servicio:** `pulseaudio` / `alsa` (`snd_hda_intel`) | **Severidad:** Baja | **Tiempo est.:** 5 min | **Permisos requeridos:** `sudo` (root)
* **Anterior:** [`INC-2026-12`: Post-Mortem por pérdida de audio en PulseAudio](../incidents/inc-2026-12-audio-alc887.md)
* **Siguiente:** [Bitácora `2026-12-12`](../shift-logs/2026-12-12.md)
* **Relacionados:** Ticket [`#INC-012`](../tickets/pendients/INC-012.md), [Guía: Resolver problemas de audio](../../docs/guides/audio-troubleshooting.md)

---

## Disparador (Trigger)
* Al encender o reiniciar la estación de trabajo (`PabloSRV`), no hay salida de audio por el conector trasero (*Line Out*) a pesar de que el dispositivo figura en la barra de tareas, requiriendo desconectar y volver a conectar físicamente el cable jack para que emita sonido.

---

## 1. Verificaciones previas
Confirmar las tarjetas detectadas por ALSA, los perfiles activos y el estado del servicio de usuario `pulseaudio`:

```bash
systemctl --user status pulseaudio.service --no-pager
pactl list cards short
pactl list sinks | grep -E "Name:|State:|Active Port:|Mute:"
```
* **Resultado esperado en estado de fallo:** `pulseaudio.service` está `active (running)`, `alsa_card.pci-0000_00_01.1` (HDMI) es la tarjeta `0` y `alsa_card.pci-0000_00_14.2` (`Realtek ALC887-VD`) es la tarjeta `1`. El puerto activo de salida trasera (`analog-output-lineout`) no se inicializa en frío o los canales ALSA arrancan muteados.

---

## 2. Pasos de ejecución

### A. Desmutear y fijar niveles físicos en ALSA (Tarjeta 1)
1. Activar al 100 % y desmutear los canales analógicos reales del chip Realtek ALC887-VD mediante `amixer`:
   ```bash
   amixer -c 1 sset Master 100% unmute
   amixer -c 1 sset PCM 100% unmute
   amixer -c 1 sset Front 100% unmute
   amixer -c 1 sset Surround 100% unmute
   amixer -c 1 sset Headphone 100% unmute
   ```
2. Guardar el estado limpio del mezclador en el sistema:
   ```bash
   sudo alsactl store
   ```

### B. Configurar perfil y puerto de salida en PulseAudio a nivel de usuario
> **Nota operativa:** No modificar `/etc/pulse/default.pa` ni deshabilitar `module-switch-on-port-available`, ya que impide la detección del perfil analógico al iniciar sesión. Utilizar siempre `~/.config/pulse/default.pa` heredando la configuración base con `.include`.

1. Crear el directorio y archivo de configuración de usuario fijando el sumidero y el puerto trasero (`analog-output-lineout`):
   ```bash
   mkdir -p ~/.config/pulse
   cat << 'INNER_EOF' > ~/.config/pulse/default.pa
   .include /etc/pulse/default.pa
   set-default-sink alsa_output.pci-0000_00_14.2.analog-stereo
   set-sink-port alsa_output.pci-0000_00_14.2.analog-stereo analog-output-lineout
   INNER_EOF
   ```
2. Limpiar bases de datos de estado previas y reiniciar `pulseaudio.service` vía `systemd`:
   ```bash
   rm -rf ~/.config/pulse/*.tdb
   systemctl --user restart pulseaudio.service
   sleep 2
   ```
3. Asegurar el perfil activo, volumen y redirección de flujos abiertos (navegadores/reproductores):
   ```bash
   pactl set-card-profile alsa_card.pci-0000_00_14.2 output:analog-stereo
   pactl set-default-sink alsa_output.pci-0000_00_14.2.analog-stereo
   pactl set-sink-port alsa_output.pci-0000_00_14.2.analog-stereo analog-output-lineout
   pactl set-sink-mute alsa_output.pci-0000_00_14.2.analog-stereo 0
   pactl set-sink-volume alsa_output.pci-0000_00_14.2.analog-stereo 80%
   for input in $(pactl list short sink-inputs | awk '{print $1}'); do
     pactl move-sink-input "$input" alsa_output.pci-0000_00_14.2.analog-stereo
     pactl set-sink-input-mute "$input" 0
   done
   ```

---

## 3. Validación
1. Ejecutar prueba de sonido a través de PulseAudio (`paplay`, nunca `speaker-test` directo sobre ALSA para evitar bloqueo del dispositivo):
   ```bash
   pactl info | grep "Default Sink"
   pactl list sinks | grep "Active Port:"
   paplay /usr/share/sounds/alsa/Front_Center.wav
   ```
* **Resultado esperado:** `Default Sink` devuelve `alsa_output.pci-0000_00_14.2.analog-stereo`, `Active Port` devuelve `analog-output-lineout` y se escucha claramente *"Front Center"* por los altavoces. Si un navegador estaba abierto antes del reinicio del servicio, recargar la pestaña (`F5`).

---

## 4. Rollback (Reversión)
Si se requiere volver a la configuración por defecto de PulseAudio:

1. Eliminar la configuración personalizada de usuario y reiniciar el servicio:
   ```bash
   rm -f ~/.config/pulse/default.pa ~/.config/pulse/*.tdb
   systemctl --user restart pulseaudio.service
   ```

---

## 5. Problemas conocidos / variantes

### Variante B — Sin sinks en PulseAudio y número de tarjeta distinto (ej. card 0)
* **Síntomas observados:** `pulseaudio.service` activo y la placa PCI detectada (ej. `alsa_card.pci-0000_00_1b.0`), pero `pactl list sinks` no devuelve ninguna salida. Al ejecutar `amixer` con índice hardcodeado falla: `amixer -c 1 ...` → `Invalid card number '1'` (la única tarjeta real es la `0`).
* **Ruido secundario (no causal):** en logs puede aparecer `GetManagedObjects() failed: org.freedesktop.DBus.Error.TimedOut` (servicio Bluetooth/BlueZ). No explica por sí solo la falta de salida PCI.
* **Diagnóstico:**
  ```bash
  pactl list cards short
  cat /proc/asound/cards
  pactl list sinks short
  pactl list cards | grep -E "Name:|Active Profile:|output:"
  ```
  - Confirmar el índice real de la tarjeta (en este caso `0`, no `1`).
  - Si `pactl list sinks` está vacío, revisar si la tarjeta tiene `Active Profile: off` (sin perfil de salida no se crea sink).
* **Resolución confirmada (este caso):** desmutear canales ALSA usando la tarjeta correcta y persistir estado.
  ```bash
  amixer -c 0 sset Master 100% unmute
  amixer -c 0 sset PCM 100% unmute
  sudo alsactl store
  ```
* **Si además no existe sink por perfil desactivado:** activar un perfil de salida de la tarjeta real (ajustar nombre de card/perfil según `pactl list cards`).
  ```bash
  pactl set-card-profile <alsa_card.pci-XXXX> output:analog-stereo
  pactl list sinks short
  paplay /usr/share/sounds/alsa/Front_Center.wav
  ```
* **Nota:** en el runbook original los comandos usan `-c 1` y nombres de sink/puerto del caso Realtek ALC887-VD (`pci-0000_00_14.2`); son **ejemplos de ese equipo**. Siempre reemplazar por la tarjeta/sink/puerto reales del host afectado.
