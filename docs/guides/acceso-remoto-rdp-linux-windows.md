# Guía: Acceso remoto RDP entre Linux y Windows (LAN y Tailscale)

## Metadatos
* **Categoría:** `docs/guides/` · Redes / Acceso remoto a escritorios
* **Relacionados:** [Herramienta: xrdp](../../tools/xrdp.md), [Herramienta: FreeRDP](../../tools/freerdp.md), [Herramienta: Tailscale](../../tools/tailscale.md), [Guía: Instalación y ejecución de Tailscale](./guia-tailscale.md), [Rutina de operación](../modulo1/06-sistemas-operativos.md#rutina-de-operación)

---

## Antes de empezar: servidor vs. cliente

**RDP** (*Remote Desktop Protocol*, protocolo de escritorio remoto; ver [glosario](../glosario.md)) permite ver y controlar el escritorio de otro equipo por red, usando el **puerto TCP 3389**. Es importante no confundir los papeles de cada herramienta:

| Sentido de la conexión | Servidor (recibe) | Cliente (se conecta) |
|---|---|---|
| Windows → Linux | [`xrdp`](../../tools/xrdp.md) en Debian | `mstsc` («Conexión a Escritorio remoto») en Windows |
| Linux → Windows | «Escritorio remoto» de Windows | [`xfreerdp3`](../../tools/freerdp.md) (FreeRDP) en Debian |

> `xrdp` **no** permite conectarse desde Linux al escritorio de Windows; para eso se usa FreeRDP.

El ejercicio se repite en dos escenarios para comprobar que el acceso remoto no depende de compartir una misma red local:

1. **Etapa 1 — LAN directa:** ambos equipos conectados al hotspot del celular (sin necesidad de Internet).
2. **Etapa 2 — Tailscale:** misma conexión RDP sobre la red privada virtual, incluso estando en redes distintas.

| Característica | Hotspot directo | Tailscale |
|---|---|---|
| Necesita Internet | No | Sí, normalmente |
| Misma red Wi-Fi | Sí | No |
| IP estable entre redes | No necesariamente | Sí, IP privada `100.x` / [MagicDNS](../glosario.md) |
| RDP | Sí | Sí |
| Configuración | Muy sencilla | Requiere instalar Tailscale |
| Comunicación entre redes diferentes | No directamente | Sí |

## Etapa 1: Conexión directa por hotspot (LAN)

### Paso 1: Conectividad base

1. Activá el hotspot Wi-Fi del celular y conectá la PC Debian y la laptop Windows a esa misma red.
2. Anotá la IP local de cada equipo:
   - En Debian: `ip a`
   - En Windows (PowerShell): `ipconfig`
3. Verificá conectividad cruzada con `ping` desde cada equipo hacia la IP del otro (por ejemplo, `ping 192.168.43.10`).

### Paso 2: Windows → Linux con `xrdp`

1. En Debian, instalá y habilitá el servicio:

   ```bash
   sudo apt update && sudo apt install xrdp -y
   sudo systemctl enable --now xrdp
   ```

2. Confirmá que escucha en el puerto 3389:

   ```bash
   ss -lntp | grep 3389
   ```

3. En Windows, abrí «Conexión a Escritorio remoto» (`mstsc`), ingresá la **IP local de Debian** e iniciá sesión con el usuario y la contraseña de Linux.
4. **Criterio de éxito:** se abre el escritorio de Debian dentro de la ventana de Windows.

### Paso 3: Linux → Windows con FreeRDP

1. En Windows, habilitá «Escritorio remoto» (Configuración → Sistema → Escritorio remoto; requiere edición Pro/Enterprise) y anotá la IP local y el usuario de Windows.
2. En Debian, instalá el cliente y conectate:

   ```bash
   sudo apt install freerdp3-x11 -y
   xfreerdp3 /u:usuario /v:IP_LAN_WINDOWS /size:1280x800
   ```

   > En Debian 13 (*trixie*) el paquete es `freerdp3-x11` y el binario `xfreerdp3`; en Debian 12 (*bookworm*) era `freerdp2-x11` / `xfreerdp`.

3. **Criterio de éxito:** se abre la sesión de Windows desde Debian (pedirá la contraseña de Windows).

## Etapa 2: Repetir el mismo ejercicio sobre Tailscale

### Paso 1: Unir ambos equipos a la misma tailnet

1. Instalá y conectá Tailscale en Debian y en Windows siguiendo la [Guía de instalación y ejecución de Tailscale](./guia-tailscale.md).
2. Anotá la IP de Tailscale de cada equipo:
   - En Debian: `tailscale ip -4`
   - En Windows (PowerShell): `tailscale ip -4`
3. Si está habilitado [MagicDNS](../glosario.md), también podés usar el nombre de máquina (`nombre.tailXXXX.ts.net`) en lugar de la IP.

### Paso 2: Repetir las dos conexiones RDP

1. **Windows → Debian:** en `mstsc`, ingresá la IP `100.x` (o el nombre MagicDNS) de Debian y las credenciales de Linux. No hace falta reinstalar `xrdp`.
2. **Debian → Windows:** ejecutá `xfreerdp3 /u:usuario /v:IP_TAILSCALE_WINDOWS /size:1280x800` con la IP `100.x` (o nombre MagicDNS) de Windows.
3. **Criterio de éxito:** ambas conexiones funcionan aunque los equipos estén en hotspots o redes distintas, sin abrir puertos en ningún router.

### Arquitectura

```mermaid
flowchart LR
  subgraph Tailnet["Red privada Tailscale (tailnet)"]
    Debian["PC Debian<br/>xrdp (servidor) + FreeRDP (cliente)<br/>100.x.x.10"]
    Windows["Laptop Windows<br/>mstsc (cliente) + Escritorio remoto (servidor)<br/>100.x.x.20"]
  end
  Windows -->|"mstsc → xrdp (3389)"| Debian
  Debian -->|"xfreerdp3 → Escritorio remoto (3389)"| Windows
  Debian -. "túnel cifrado Tailscale" .- Windows
```

> Las IPs `100.x.x.10` y `100.x.x.20` son ilustrativas; cada equipo recibe la suya al unirse a la tailnet.

## Seguridad y validación

- **RDP nunca debe quedar expuesto directamente a Internet** (ver [Rutina de operación](../modulo1/06-sistemas-operativos.md#rutina-de-operación)). Con Tailscale, limitá el puerto 3389 a la interfaz de la VPN:

  ```bash
  sudo ufw allow in on tailscale0 to any port 3389 proto tcp
  ```

- Complementá con ACLs en el panel de Tailscale para autorizar solo a los equipos/usuarios que deben acceder.
- Validá en ambos sentidos: `systemctl status xrdp`, `ss -lntp | grep 3389`, `tailscale status` y prueba real de inicio de sesión.

## Problemas conocidos

| Síntoma | Causa probable / ajuste |
|---|---|
| `mstsc` conecta pero queda pantalla negra | Debian sin entorno de escritorio instalado o sesión X11 no inicia; instalar un entorno liviano (`sudo apt install xfce4`) y definirlo en `~/.xsession` con `exec startxfce4`. |
| «Error de autenticación» al entrar a Debian | El usuario debe existir en Linux, tener contraseña activa y no estar restringido a `root`; `xrdp` usa PAM del sistema. |
| `xfreerdp3` falla contra Windows | Verificar que «Escritorio remoto» esté habilitado, que el usuario tenga permiso y que el firewall de Windows permita RDP en la red usada (LAN o Tailscale). |
| Windows no crea el listener `rdp-tcp` ni escucha en `3389` | Puede haber servicios dependientes detenidos, `TermService` colgado o un certificado RDP sin clave privada; seguir [RB-007: Restaurar el listener `rdp-tcp`](../../ops/runbooks/RB-007-restaurar-listener-rdp-termservice-windows.md). |
| Funciona por hotspot pero no por Tailscale | Comprobar `tailscale status` en ambos equipos y que se usó la IP `100.x` / nombre MagicDNS, no la IP del hotspot. |
