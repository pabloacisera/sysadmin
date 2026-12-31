# xrdp

**xrdp** es un servidor de **RDP** (protocolo de escritorio remoto; ver [glosario](../docs/glosario.md)) para Linux. Permite que un equipo con Windows se conecte a un escritorio Linux usando la app «Conexión a Escritorio remoto» (`mstsc`), sin instalar software adicional en Windows.

Escucha por defecto en el **puerto TCP 3389** y crea una sesión gráfica para cada usuario que inicia sesión con su usuario y contraseña de Linux.

## ¿Para qué sirve?

1. Administrar un equipo Linux con interfaz gráfica desde Windows.
2. Acceder a aplicaciones de escritorio instaladas en Linux sin estar físicamente frente al equipo.
3. Practicar acceso remoto en un laboratorio, primero en una red local (hotspot) y luego sobre una VPN como [Tailscale](./tailscale.md).

## Qué NO hace

`xrdp` **no es un cliente**: no sirve para que Linux se conecte al escritorio remoto de Windows. Para ese sentido se usa [FreeRDP](./freerdp.md) (`xfreerdp3`).

| Sentido de la conexión | Servidor | Cliente |
|---|---|---|
| Windows → Linux | `xrdp` en Linux | `mstsc` en Windows |
| Linux → Windows | «Escritorio remoto» de Windows | `xfreerdp3` (FreeRDP) en Linux |

## Seguridad

- **Nunca exponer el puerto 3389 directamente a Internet** (ver [Rutina de operación](../docs/modulo1/06-sistemas-operativos.md#rutina-de-operación)); usar una VPN como Tailscale o restringir el firewall a la red conocida.
- Iniciar sesión con usuarios sin privilegios de `root` y contraseñas fuertes.

**Siguiente lectura:** [Acceso remoto RDP entre Linux y Windows (LAN y Tailscale)](../docs/guides/acceso-remoto-rdp-linux-windows.md)
