Si el audio de un video de youtube no se reproduce:

1. primero debemos saber si el hardware de sonido responde, y cual su controlador

```bash
speaker-test -c 2 -t wav
```

Si el test anterior  funciona el problema es el navegador o la aplicación que usamos, no un problema de hardware de audio o de conexion de parlantes.

> **Nota operativa:** En sistemas que usan **PulseAudio**, ejecutar `speaker-test` directamente sobre ALSA puede provocar contención y bloquear el dispositivo de sonido (ver incidente [`INC-2026-12`](../../ops/incidents/inc-2026-12-audio-alc887.md)). Para validar salida en un entorno con PulseAudio activo, utilizar `paplay`.