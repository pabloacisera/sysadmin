# Método de troubleshooting (diagnóstico por capas)

## Metadatos
* **Categoría:** `docs/guides/` · Operación / Soporte
* **Relacionados:** [ITSM, ITIL y Gestión de Tickets](../modulo1/08-itsm-itil-y-tickets.md), [Documentación (bitácora, runbook, incidente)](../modulo1/09-documentacion.md), [Glosario](../glosario.md), [Rutina de operación](../modulo1/06-sistemas-operativos.md#rutina-de-operación)

---

## Propósito

Plantilla única para diagnosticar fallas en cualquier práctica o incidente. El objetivo no es solo "que vuelva a funcionar", sino **demostrar cómo se pensó** el problema: alcance, hipótesis, evidencia, cambio mínimo, validación y prevención.

> **Términos:** *DNS* resuelve nombres a IP; *puerto* identifica un servicio dentro de un equipo; *log* es el registro de eventos del sistema; *runbook* es el paso a paso operativo. Ver [glosario](../glosario.md).

## Regla de uso (aplica a todo lab/incidente)

Cada práctica o caso debe responder:

1. **¿Dónde se usa en un trabajo real?**
2. **¿Qué problema resuelve?**
3. **¿Cómo se diagnostica cuando falla?**
4. **¿Cómo demuestro que sé administrarla?** (evidencia: comando/salida/captura/ticket)

## Flujo fijo de diagnóstico

No saltar pasos sin evidencia. Avanzar por capas, de lo simple a lo específico:

| Paso | Pregunta | Qué verificar | Ejemplo de evidencia |
|---|---|---|---|
| 1. Alcance | ¿A quién afecta? ¿Desde cuándo? ¿Qué cambió? | 1 usuario / varios / todo un servicio; inicio del fallo; cambios recientes | Ticket con síntoma, hora, impacto |
| 2. Reproducir | ¿Puedo ver el fallo? | Repetir la acción del usuario; anotar mensaje exacto | Mensaje de error, código, captura |
| 3. Conectividad | ¿Hay camino de red? | Link/Wi-Fi, IP, gateway, ping al destino | `ip a`/`ipconfig`, `ping` |
| 4. DNS/IP/nombre | ¿Resuelve el nombre correcto? | DNS, nombre/hostname, IP directa vs. nombre | `nslookup`/`dig`, prueba por IP |
| 5. Autenticación | ¿La identidad es válida? | Usuario/contraseña, bloqueo, MFA, credenciales guardadas, certificado/clave | Error de login, estado de cuenta |
| 6. Permisos | ¿Tiene permiso al recurso? | Grupos, ACL, permisos de share/carpeta/servicio, políticas | "acceso denegado" vs. "no conecta" |
| 7. Servicio/proceso | ¿El servicio está sano? | Estado del servicio, puerto escuchando, proceso colgado, recursos (CPU/RAM/disco) | `systemctl status`/Servicios, `ss`/`netstat` |
| 8. Logs | ¿Qué registró el sistema? | Logs del servicio, sistema, aplicación, visor de eventos | `journalctl`, Event Viewer, log de app |
| 9. Hipótesis | ¿Cuál es la causa más probable? | Explicar causa con evidencia; definir cambio mínimo | "DNS apunta a IP vieja porque..." |
| 10. Cambio mínimo | Aplicar la corrección más pequeña y segura | Un cambio por vez; registrar qué se tocó | Comando/configuración aplicada |
| 11. Validación | ¿El usuario puede operar? | Repetir la prueba original; probar caso afectado y uno sano | Misma acción del paso 2 funciona |
| 12. Cierre | Documentar y prevenir | Ticket/runbook/incidente/bitácora; causa raíz; acción preventiva | Evidencia final + rollback conocido |

## Comandos equivalentes (Linux / Windows)

| Capa | Linux (ejemplos) | Windows (ejemplos) |
|---|---|---|
| Identidad/sesión | `whoami`, `id`, `groups` | `whoami`, `whoami /groups` |
| IP / interfaz | `ip a`, `ip r` | `ipconfig /all` |
| Conectividad | `ping`, `traceroute` | `ping`, `tracert` |
| DNS | `resolvectl status`, `dig`, `getent hosts` | `nslookup`, `Resolve-DnsName` |
| Puerto/servicio | `ss -lntp`, `curl -I` | `netstat -ano`, `Test-NetConnection host -Port 445` |
| Servicio/proceso | `systemctl status`, `ps`, `top` | Servicios (`services.msc`), `Get-Service`, Task Manager |
| Logs | `journalctl -u <svc> -b`, `/var/log/` | Visor de eventos (Event Viewer), logs de app |
| Disco/recursos | `df -h`, `free -h`, `lsblk` | `Get-Volume`, Task Manager, `wmic logicaldisk` |
| Compartidos SMB | `smbclient -L //host -U user` | `net use`, `Test-NetConnection host -Port 445` |
| RDP | `ss -lntp | grep 3389` | `qwinsta`, `netstat -ano | findstr :3389` |

> Los comandos son referencia: elegir el mínimo necesario y registrar la salida relevante (no pegar todo sin contexto).

## Plantilla de evidencia (copiar en ticket/bitácora)

```text
Caso/Ticket:
Fecha/Hora:
Reportado por:
Síntoma (qué no funciona):
Alcance (1 usuario / varios / servicio):
Impacto/Urgencia:

Diagnóstico realizado (paso -> evidencia):
- Alcance/Reproducción:
- Conectividad/DNS:
- Autenticación/Permisos:
- Servicio/Proceso/Puerto:
- Logs:

Hipótesis / causa:
Cambio aplicado (mínimo):
Validación (prueba original):
Rollback (si falla):
Cierre: [resuelto | escalado | pendiente] + evidencia
Acción preventiva / aprendizaje:
```

## Criterios de calidad

- No confundir síntoma con causa ("no navega" no es la causa).
- Separar capas: un fallo de DNS no se arregla reinstalando la app.
- Un cambio por vez; si no se validó, no está resuelto.
- Si hay riesgo, definir rollback antes de tocar.
- Cerrar con evidencia reproducible y registrar el caso (ticket/bitácora/runbook o incidente según corresponda).
