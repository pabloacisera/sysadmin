# Flujo: Input Leap — despliegue server Linux + cliente (Windows/Linux)

## Metadatos
- **Tipo:** Planificado / Despliegue y habilitación de servicio
- **Estado:** En validación operativa (enlace y persistencia tras reinicio)
- **Servicio:** Input Leap (KVM por software) — servidor en Debian 12 (`PabloSRV`) y clientes (`DESKTOP-EBM8FEN` Windows / cliente Linux Debian)
- **Fecha:** 2026-12-13
- **Disparador:** Necesidad de compartir teclado/ratón entre equipos de forma persistente (KVM por software).
- **Cadena (Anterior/Siguiente):**
  1. [RB-004](../ops/runbooks/RB-004-instalacion-input-leap-tarball.md) — instalación manual desde tarball en Debian 12
  2. [SOP-003](../ops/sop/SOP-003-despliegue-servicio-user.md) — servicio `systemd --user` para `input-leaps` (servidor)
  3. Cliente (según SO):
     - [SOP-004](../ops/sop/SOP-004-cliente-input-leap-windows.md) — cliente Windows (tarea programada/GUI)
     - [SOP-007](../ops/sop/SOP-007-cliente-input-leap-linux.md) — cliente Linux (`systemd --user`, `input-leapc`)
  4. [Shift-log 2026-12-13](../ops/shift-logs/2026-12-13.md) — registro de turno y pendientes de validación
- **Documentación relacionada:** [SOP-002 (servicios system de referencia)](../ops/sop/SOP-002-despliegue-servicio-root.md), [Guía: Instalación de software (tarball/.deb)](../docs/guides/software-installation.md)

## Resumen
Se instaló Input Leap manualmente en Debian 12 desde tarball (sin paquete `.deb` disponible para la versión objetivo), se lo integró como servicio de usuario con `systemd --user` y se configuraron clientes para autostart. El flujo queda con validación pendiente de enlace extremo a extremo y persistencia tras reinicio.

## Flujo dinámico (resolución/despliegue)

1. **Preparación / instalación base (Linux server)** — Descargar/verificar tarball, extraer e instalar binarios en `/usr/local` (o ruta definida), validar ejecución de `input-leapc`/`input-leaps`.  
   *Evidencia:* [RB-004](../ops/runbooks/RB-004-instalacion-input-leap-tarball.md).
2. **Persistencia del servidor (Linux)** — Crear unidad `~/.config/systemd/user/`, habilitar con `systemctl --user enable --now`, validar estado/logs y (según caso) `loginctl enable-linger`.  
   *Evidencia:* [SOP-003](../ops/sop/SOP-003-despliegue-servicio-user.md).
3. **Configuración del cliente (según SO)** — Configurar nombre de pantalla/servidor y habilitar arranque automático/persistencia.
   - **Windows:** tarea programada o GUI en bandeja. *Evidencia:* [SOP-004](../ops/sop/SOP-004-cliente-input-leap-windows.md).
   - **Linux (Debian):** servicio `systemd --user` que ejecuta `input-leapc` con `--name` e IP del servidor (sin `server.conf`; el cliente no lee config de topología). *Evidencia:* [SOP-007](../ops/sop/SOP-007-cliente-input-leap-linux.md).
4. **Validación operativa y registro** — Comprobar enlace servidor ↔ cliente y persistencia tras reinicio; registrar pendientes en bitácora.  
   *Evidencia:* [Shift-log 2026-12-13](../ops/shift-logs/2026-12-13.md) (pendiente de validación final).

## Diagrama

```mermaid
flowchart LR
  R["RB-004<br/>Instalación tarball (Debian)"] --> S3["SOP-003<br/>Servicio systemd --user (server)"]
  S3 --> S4["SOP-004<br/>Cliente Windows + persistencia"]
  S3 --> S7["SOP-007<br/>Cliente Linux + systemd --user"]
  S4 --> L["Shift-log 2026-12-13<br/>Registro / pendientes"]
  S7 --> L
  L -. pendiente .-> V["Validar enlace y persistencia<br/>tras reinicio (server+cliente)"]

  R -. relacionado .-> G["Guide: software-installation"]
  S3 -. relacionado .-> S2["SOP-002<br/>Servicios system (referencia)"]
```

## Lecciones / puntos de control
- Cuando no hay paquete nativo para la distro/versión, documentar instalación por tarball con verificación de origen y binarios.
- Para apps de sesión gráfica de usuario, preferir `systemd --user` sobre servicio de sistema.
- `input-leapc` (cliente) recibe parámetros por CLI (`--name`, IP/host servidor) y **no** usa `server.conf`; la topología vive en el servidor (`input-leaps --config`).
- La cadena no se cierra hasta validar funcionamiento extremo a extremo y persistencia tras reinicio en ambos extremos.
