# Flujo: Acceso remoto RDP entre Linux y Windows (hotspot → Tailscale)

## Metadatos
- **Tipo:** Planificado / Laboratorio (dos etapas de conectividad)
- **Estado:** Documentado para ejecución en laboratorio
- **Servicio:** RDP (`xrdp` en Debian, `mstsc` y «Escritorio remoto» en Windows, `xfreerdp3` en Debian) sobre LAN y Tailscale
- **Fecha:** 2026-12-24
- **Disparador:** Enseñar acceso remoto a escritorios en ambos sentidos y comparar conexión directa por hotspot con conexión sobre VPN (Tailscale)
- **Artefactos de la cadena:**
  1. [Herramienta: xrdp](../tools/xrdp.md) y [Herramienta: FreeRDP](../tools/freerdp.md) — identificar servidor vs. cliente según el sentido de la conexión
  2. [Herramienta: Tailscale](../tools/tailscale.md) y [Guía: Instalación y ejecución de Tailscale](../docs/guides/guia-tailscale.md) — preparar la red privada para la Etapa 2
  3. [Guía: Acceso remoto RDP entre Linux y Windows (LAN y Tailscale)](../docs/guides/acceso-remoto-rdp-linux-windows.md) — ejecución de la Etapa 1 (hotspot) y la Etapa 2 (Tailscale), validación y seguridad
- **Documentación relacionada:** [Rutina de operación (acceso remoto / firewall)](../docs/modulo1/06-sistemas-operativos.md#rutina-de-operación), [Glosario](../docs/glosario.md)

## Flujo dinámico (paso → evidencia)

1. **Elegir la herramienta según el sentido de la conexión** — Windows → Linux usa `xrdp` + `mstsc`; Linux → Windows usa `xfreerdp3` + «Escritorio remoto» de Windows.  
   *Evidencia:* [tools/xrdp.md](../tools/xrdp.md), [tools/freerdp.md](../tools/freerdp.md).
2. **Etapa 1: validar LAN por hotspot** — IP local en cada equipo, `ping` cruzado, `xrdp` habilitado en Debian, `mstsc` desde Windows y `xfreerdp3` desde Linux.  
   *Evidencia:* [Guía, Etapa 1](../docs/guides/acceso-remoto-rdp-linux-windows.md#etapa-1-conexión-directa-por-hotspot-lan).
3. **Etapa 2: montar la capa VPN** — instalar y autenticar Tailscale en ambos equipos dentro de la misma *tailnet*, anotar IP `100.x` o nombre MagicDNS.  
   *Evidencia:* [tools/tailscale.md](../tools/tailscale.md), [docs/guides/guia-tailscale.md](../docs/guides/guia-tailscale.md).
4. **Etapa 2: repetir las mismas conexiones RDP** — `mstsc` y `xfreerdp3` apuntando a las IPs de Tailscale, sin abrir puertos en el hotspot/router.  
   *Evidencia:* [Guía, Etapa 2](../docs/guides/acceso-remoto-rdp-linux-windows.md#etapa-2-repetir-el-mismo-ejercicio-sobre-tailscale).
5. **Asegurar y validar** — restringir el puerto 3389 a `tailscale0`, revisar ACLs, comprobar `systemctl status xrdp`, `tailscale status` e inicio de sesión real en ambos sentidos.  
   *Evidencia:* [Guía, Seguridad y validación](../docs/guides/acceso-remoto-rdp-linux-windows.md#seguridad-y-validación), [Rutina de operación](../docs/modulo1/06-sistemas-operativos.md#rutina-de-operación).

## Diagrama

```mermaid
flowchart LR
  XR["tools/xrdp.md<br/>Servidor RDP en Linux"] --> G["docs/guides/acceso-remoto-rdp-linux-windows.md<br/>Etapa 1: LAN por hotspot"]
  FR["tools/freerdp.md<br/>Cliente RDP en Linux"] --> G
  TS["tools/tailscale.md"] --> GT["docs/guides/guia-tailscale.md<br/>Tailnet"]
  GT --> G
  G --> V["Validación + seguridad<br/>3389 solo en tailscale0"]
  G -. contexto .-> S["docs/modulo1/06-sistemas-operativos.md<br/>RDP nunca expuesto a Internet"]
  G -. contexto .-> GL["docs/glosario.md<br/>RDP, xrdp, FreeRDP, MagicDNS"]
```

## Lecciones / puntos de control

- `xrdp` y FreeRDP resuelven sentidos opuestos: confundirlos es el error más común al plantear el laboratorio.
- La Etapa 1 enseña IP local, DHCP del hotspot y conectividad LAN; la Etapa 2 reutiliza exactamente los mismos comandos RDP cambiando solo la dirección destino.
- Tailscale evita abrir puertos en el router: el tráfico RDP viaja dentro del túnel cifrado de la tailnet.
- El cambio de red no exige reconfigurar `xrdp` ni `xfreerdp3`; basta con que ambos equipos estén unidos a la misma tailnet.
