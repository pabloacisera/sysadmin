# Soporte de puesto Windows 10/11 (cliente)

## Metadatos
* **Categoría:** `docs/guides/` · Soporte / Help Desk N1
* **Relacionados:** [Método de troubleshooting](./metodo-troubleshooting.md), [Acceso remoto RDP entre Linux y Windows](./acceso-remoto-rdp-linux-windows.md), [Guía: Instalación y configuración de Samba](./instalacion-samba.md), [SOP-006: Mapeo persistente de unidades SMB en Windows](../../ops/sop/SOP-006-mapeo-persistente-unidades-smb-windows.md), [RB-006: Limpieza de unidades SMB fantasma en Windows](../../ops/runbooks/RB-006-limpieza-unidades-smb-fantasma-windows.md), [RB-007: Restaurar listener RDP en Windows](../../ops/runbooks/RB-007-restaurar-listener-rdp-termservice-windows.md), [Glosario](../glosario.md)

---

## Propósito

Checklist para atender incidentes típicos de **puesto de trabajo Windows 10/11** (cliente, no Windows Server). Se usa en prácticas de help desk/N1: diagnosticar, resolver, validar y dejar evidencia. 

> Usar junto con [Método de troubleshooting](./metodo-troubleshooting.md). Cada caso debe dejar evidencia en ticket/bitácora.

## Alcance y límite

- **Aplica a:** Windows 10/11 en laptop/PC de usuario (entorno local o de laboratorio).
- **No es:** administración de Windows Server. Los servicios de directorio del curso se resuelven con Samba AD DC en Linux (sin licencias Windows Server).
- **Escalar a N2/infra** cuando: falla el servidor/servicio central, hay problema de red estructural, permisos de directorio/AD, fallo de hardware confirmado, o el caso supera el alcance/tiempo de N1.

## 1) Datos mínimos a pedir al usuario (antes de tocar)

- ¿Qué estabas haciendo? ¿Qué esperabas? ¿Qué pasó? (mensaje exacto/captura).
- ¿Desde cuándo? ¿Cambió algo? (actualización, contraseña, cable, VPN).
- ¿Te pasa solo a vos o a otros? ¿En esta red o en todas?
- Equipo, usuario afectado, hora, impacto (puede trabajar o no).

## 2) Diagnóstico local del equipo

| Qué revisar | Cómo | Qué buscar |
|---|---|---|
| Sesión/identidad | `whoami`, `whoami /groups` | Usuario correcto, grupos/permisos esperados |
| Recursos | Administrador de tareas (Rendimiento) | CPU/RAM/disco al 100%, procesos colgados |
| Disco | Explorador / `Get-Volume` | Poco espacio libre (afecta updates y rendimiento) |
| Servicios | `services.msc` / `Get-Service` | Servicio necesario detenido o colgado |
| Eventos | Visor de eventos (Sistema/Aplicación) | Errores recientes en la hora del fallo |
| Inicio | Administrador de tareas > Inicio | Apps que degradan arranque/rendimiento |
| Actualizaciones | Configuración > Windows Update | Actualización pendiente/fallida |

Comandos útiles (PowerShell):

```powershell
whoami
Get-Service | Where-Object {$_.Status -ne 'Running'} | Select-Object -First 20 Name,Status
Get-Volume
ipconfig /all
```

## 3) Diagnóstico de red (Windows)

```powershell
ipconfig /all                  # IP, máscara, gateway, DNS, DHCP
ping <gateway>                 # conectividad local
ping 8.8.8.8                   # salida a Internet por IP
nslookup <dominio>             # resolución DNS
tracert <dominio-o-ip>         # ruta
Test-NetConnection <host> -Port 445   # prueba puerto (ej. SMB)
Test-NetConnection <host> -Port 3389  # prueba puerto RDP
```

Lectura rápida:
- **Falla ping a gateway**: problema local/Wi-Fi/cable/DHCP.
- **Ping por IP funciona, por nombre no**: problema DNS.
- **IP 169.254.x.x**: no obtuvo IP por DHCP.
- **Puerto cerrado/timeout**: firewall, servicio caído o ruta bloqueada.

## 4) Casos típicos (síntoma → diagnóstico → acción)

### No navega / sin Internet
- Verificar IP/gateway/DNS (`ipconfig /all`), `ping` a gateway, a IP pública, `nslookup`.
- Revisar perfil de red y firewall; Wi-Fi conectado pero sin acceso; renovar DHCP (`ipconfig /release`, `ipconfig /renew`) si corresponde.
- Aislar: ¿solo navegador, solo este equipo, solo esta red?

### Impresora no imprime
- Verificar encendido/red/USB, IP de la impresora (si es de red), ping a la impresora.
- Revisar **cola de impresión** (trabajos trabados), servicio *Print Spooler*, driver y puerto configurado.
- Prueba mínima: imprimir página de prueba; reinstalar/ajustar driver solo con evidencia.

```powershell
Get-Service Spooler
```

### Aplicación no abre / falla
- Reproducir error; revisar Visor de eventos (Aplicación) y requisitos.
- Verificar si hay proceso colgado (finalizar y reintentar), espacio en disco, permisos.
- Reinstalar solo si se confirmó instalación corrupta; registrar versión y cambio.

### PC lenta
- Revisar CPU/RAM/disco en Administrador de tareas; espacio libre; inicio automático; updates en curso.
- Descartar malware según política del entorno (escalar si corresponde); no "optimizar" a ciegas.

### Acceso RDP no conecta (Windows como destino)
- Verificar red/Tailscale, IP/hostname correcto, puerto 3389 (`Test-NetConnection`).
- En el equipo Windows destino: servicio Escritorio remoto, firewall, listener.
- Usar runbook: [RB-007](../../ops/runbooks/RB-007-restaurar-listener-rdp-termservice-windows.md). Contexto: [guía RDP](./acceso-remoto-rdp-linux-windows.md).

### Unidad de red SMB falla (Samba)
- Verificar conectividad al servidor (`Test-NetConnection <host> -Port 445`), nombre/IP correcto.
- Revisar credenciales guardadas (`cmdkey /list`) y mapeos (`net use`).
- Para mapear persistente: [SOP-006](../../ops/sop/SOP-006-mapeo-persistente-unidades-smb-windows.md). Para unidades "fantasma": [RB-006](../../ops/runbooks/RB-006-limpieza-unidades-smb-fantasma-windows.md).

## 5) Instalación de software y drivers

- Instalar desde fuente confiable/oficial; verificar versión y compatibilidad.
- Registrar qué se instaló, versión, hora y motivo (ticket).
- Para drivers: preferir driver del fabricante/modelo correcto; crear punto de restauración o respaldo previo si el cambio es riesgoso.
- Validar con el usuario: la función original funciona.

## 6) Impresoras (checklist rápido)

1. Física/red: encendida, conectada, misma red, IP conocida.
2. Windows: impresora instalada, driver correcto, puerto correcto (TCP/IP o USB).
3. Cola: sin trabajos trabados; reiniciar *Spooler* si aplica.
4. Prueba: página de prueba y documento real del usuario.
5. Evidencia: IP/driver/puerto y resultado.

## 7) Cierre y evidencia

Registrar en ticket/bitácora (ver plantilla en [método de troubleshooting](./metodo-troubleshooting.md)):
- síntoma, alcance, diagnóstico, causa, cambio realizado, validación con el usuario, rollback si aplica.
- Si se escaló: qué se probó, evidencia y motivo de escalamiento.
