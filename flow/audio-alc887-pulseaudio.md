# Flujo: Audio Realtek ALC887 — sin salida tras arranque en frío

## Metadatos
- **Tipo:** Reactivo / Incidente
- **Estado:** Pendiente de validación (confirmar en reinicio en frío)
- **Servicio:** Audio de estación de trabajo (`PulseAudio` / ALSA — Realtek ALC887-VD, `PabloSRV`)
- **Fecha:** 2026-12-12
- **Disparador:** Sin audio por salida trasera (*Line Out*) tras encender/reiniciar; el audio vuelve solo al reconectar físicamente el jack.
- **Cadena (Anterior/Siguiente):**
  1. [INC-012](../ops/tickets/pendients/INC-012.md) — ticket / reporte inicial
  2. [INC-2026-12](../ops/incidents/inc-2026-12-audio-alc887.md) — post-mortem / RCA (incluye incidente derivado por `speaker-test` + config global)
  3. [RB-002](../ops/runbooks/RB-002-audio-realtek-alc887.md) — runbook de recuperación y fijación
  4. [Shift-log 2026-12-12](../ops/shift-logs/2026-12-12.md) — registro de turno
- **Documentación relacionada:** [Guía: Resolver problemas de audio](../docs/guides/audio-troubleshooting.md)

## Resumen
Tras arranque en frío, el códec Realtek ALC887-VD quedaba con canales/puerto sin inicializar correctamente. Durante el diagnóstico se provocó un bloqueo adicional del dispositivo por usar `speaker-test` (ALSA directo) con PulseAudio activo y una edición global de PulseAudio. Se recuperó el audio, se fijó el sink/puerto por usuario y se persistió el estado ALSA; queda pendiente validar en reinicio en frío.

## Flujo dinámico (resolución)

1. **Detección / reporte** — Usuario reporta ausencia de audio en *Line Out* tras arranque; workaround físico (reconectar jack). Se abre ticket.  
   *Evidencia:* [INC-012](../ops/tickets/pendients/INC-012.md).
2. **Diagnóstico** — Se identifican tarjetas (`HDA ATI HDMI` card 0, `Realtek ALC887-VD` card 1) y se comprueba inicialización incompleta de canales/puerto en ALSA.  
   *Evidencia:* [INC-012](../ops/tickets/pendients/INC-012.md), [INC-2026-12](../ops/incidents/inc-2026-12-audio-alc887.md).
3. **Incidente derivado (contención fallida)** — La prueba `speaker-test` sobre ALSA con PulseAudio activo y la edición global de `/etc/pulse/default.pa` bloquean el dispositivo.  
   *Evidencia:* [INC-2026-12](../ops/incidents/inc-2026-12-audio-alc887.md).
4. **Recuperación / corrección** — Se restablece `pulseaudio` (user service), se desmutean canales ALSA (`amixer -c 1`), se persiste con `alsactl store` y se fija sink/puerto por usuario en `~/.config/pulse/default.pa` (`analog-output-lineout`).  
   *Evidencia:* [RB-002](../ops/runbooks/RB-002-audio-realtek-alc887.md), [INC-012](../ops/tickets/pendients/INC-012.md).
5. **Validación parcial y registro** — Audio operativo en sistema y navegador; se registra turno y queda acción pendiente: validar en reinicio en frío para cerrar INC-012.  
   *Evidencia:* [Shift-log 2026-12-12](../ops/shift-logs/2026-12-12.md), [INC-012](../ops/tickets/pendients/INC-012.md).

## Diagrama

```mermaid
flowchart LR
  T["INC-012<br/>Ticket"] --> I["INC-2026-12<br/>Post-mortem / RCA"]
  I --> R["RB-002<br/>Runbook"]
  R --> L["Shift-log 2026-12-12<br/>Registro de turno"]
  L -. pendiente .-> V["Validación reinicio en frío<br/>(cierre INC-012)"]

  R -. relacionado .-> G["Guide: audio-troubleshooting"]
  I -. relacionado .-> G
  I -. lección .-> N["No usar speaker-test sobre ALSA<br/>con PulseAudio activo; evitar config global"]
```

## Lecciones / puntos de control
- En sistemas con PulseAudio, validar salida con `paplay` (no `speaker-test` directo a ALSA).
- Preferir configuración por usuario (`~/.config/pulse/default.pa`) antes que cambios globales en `/etc/pulse/`.
- Persistir estado ALSA (`alsactl store`) tras desmutear/ajustar canales.
- Cerrar incidente solo tras validar el arranque en frío (sin reconexión física del jack).
