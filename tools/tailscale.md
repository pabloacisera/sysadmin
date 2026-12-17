# Tailscale

**Tailscale** es una VPN moderna de configuración cero (basada en WireGuard) que crea una red privada virtual cifrada entre dispositivos, sin importar la red física donde estén conectados.

A diferencia de una VPN tradicional (que concentra el tráfico en un servidor central), Tailscale arma una red en malla (*mesh*, llamada *tailnet*) donde los equipos se conectan de punto a punto cuando es posible.

## ¿Para qué sirve?

1. Acceder a servicios propios de forma remota sin abrir puertos en el router.
2. Administración remota (SSH o escritorio remoto, según el sistema).
3. Unir redes distintas (*subnet router*): un dispositivo actúa como puente hacia una red local.
4. Navegar de forma segura usando un dispositivo como salida a Internet (*exit node*).

## Ventajas

- No requiere abrir puertos.
- Atraviesa NAT y CGNAT.
- Baja latencia (conexión punto a punto).
- IPs fijas y DNS automático en la tailnet.
- ACLs (control de acceso granular) para definir quién accede a qué.

**Siguiente lectura:** [Guía de instalación y ejecución de Tailscale](../docs/guides/guia-tailscale.md)