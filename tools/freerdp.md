# FreeRDP

**FreeRDP** es una implementación libre del protocolo **RDP** (protocolo de escritorio remoto; ver [glosario](../docs/glosario.md)) que incluye el cliente `xfreerdp3` para Linux. Permite conectarse desde Linux al escritorio remoto de un equipo Windows, o a otro servidor RDP como [xrdp](./xrdp.md).

## ¿Para qué sirve?

1. Abrir una sesión gráfica de Windows desde una computadora Linux.
2. Conectarse a un servidor `xrdp` en Linux desde otro Linux.
3. Usar un cliente RDP estándar desde la terminal o un script.

## Comando base

```bash
sudo apt install freerdp3-x11 -y
xfreerdp3 /u:usuario /v:IP_DEL_EQUIPO /size:1280x800
```

> **Nombre del paquete según la versión de Debian:** en Debian 13 (*trixie*) el paquete es `freerdp3-x11` y el binario `xfreerdp3`. En Debian 12 (*bookworm*) era `freerdp2-x11` / `xfreerdp`. Los parámetros (`/u`, `/v`, `/size`) son los mismos.

> Nota: para conectarse a Windows hay que habilitar antes «Escritorio remoto» en el sistema Windows (disponible en ediciones Pro/Enterprise) y permitir el tráfico en su firewall.

## Diferencia con xrdp

- **FreeRDP (`xfreerdp3`)** es **cliente**: inicia la conexión *desde* Linux.
- **[xrdp](./xrdp.md)** es **servidor**: recibe conexiones *hacia* Linux.

## Seguridad

No conectar a equipos con RDP expuesto directamente a Internet; usar una red privada como [Tailscale](./tailscale.md) y credenciales fuertes (ver [Rutina de operación](../docs/modulo1/06-sistemas-operativos.md#rutina-de-operación)).

**Siguiente lectura:** [Acceso remoto RDP entre Linux y Windows (LAN y Tailscale)](../docs/guides/acceso-remoto-rdp-linux-windows.md)
