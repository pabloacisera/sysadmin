# Gestión de Tickets e Introducción Práctica a ITSM / ITIL

**ITSM (IT Service Management):** Significa *Gestión de Servicios de Tecnologías de la Información*. Es la disciplina y el conjunto de prácticas que definen cómo un equipo de sistemas diseña, entrega, administra y da soporte a los servicios de TI que usan los clientes o empleados.

**ITIL (Information Technology Infrastructure Library):** Es el marco de referencia (*framework*) de buenas prácticas más utilizado en el mundo para aplicar ITSM. No es un software ni una ley estricta, sino una guía operativa para poner orden en la infraestructura.

---

### ¿Para qué sirve ITIL en el día a día de un SysAdmin?

* **Estandarizar procesos:** Evita que cada administrador resuelva fallas "a su manera", creando flujos claros y repetibles.
* **Reducir interrupciones:** Permite detectar fallas recurrentes y atacar su causa raíz en lugar de aplicar parches temporales.
* **Priorizar lo urgente:** Establece reglas objetivas para decidir qué ticket atender primero cuando hay varios problemas simultáneos.
* **Garantizar trazabilidad:** Conecta las alertas, los tickets y la documentación operativa (`/ops`) para saber exactamente qué se tocó, cuándo y por qué.

---

### 1. Clasificación de Tickets (Los 4 Pilares)

En ITSM no se mezclan las emergencias con los pedidos rutinarios. Todo ticket debe clasificarse en una de estas cuatro categorías y conectarse con nuestra documentación operativa (`/ops`):

| Tipo de Ticket | Prefijo | Definición | Ejemplo en Infraestructura | Documento `/ops` vinculado |
| :--- | :--- | :--- | :--- | :--- |
| **Incidente** | `INC` | Interrupción no planificada de un servicio o degradación de su calidad. El objetivo es **restaurar el servicio rápido**. | Error `HTTP 502 Bad Gateway` en `gestionmr.artisandevs.site` o caída de túnel Cloudflare. | Se ejecuta un **Runbook** (`/ops/runbooks`) y se registra en la **Bitácora** (`/ops/shift-logs`). |
| **Problema** | `PRB` | Investigación de la **causa raíz** detrás de uno o más incidentes graves o repetitivos. | El servidor Nginx se cae cada lunes por agotamiento de inodos en `/var/log`. | Se documenta un **Post-Mortem / RCA** (`/ops/incidents`) con acciones preventivas. |
| **Solicitud de Servicio** | `REQ` | Pedido rutinario, planificado y preaprobado por parte de un usuario o equipo. | Alta de un nuevo subdominio con SSL, creación de usuario SSH o entrega de credenciales. | Se ejecuta siguiendo un **SOP** (`/ops/sops`) paso a paso. |
| **Cambio** | `CHG` | Modificación planificada de riesgo sobre sistemas o infraestructura en producción. | Actualización mayor de PostgreSQL 15 a PostgreSQL 17 o migración de servidor. | Exige aprobar un **RFC / Registro de Cambio** (`/ops/changes`) con plan de *rollback*. |

> **Nota sobre flujos dinámicos:** Esta tabla resume qué documento suele corresponder a cada pilar, pero en ITIL real los pilares **se encadenan según el caso**: por ejemplo, un `INC` repetitivo puede escalar a un `PRB` (Post-Mortem), derivar en un nuevo `SOP` o `CHG` preventivo y quedar registrado en la bitácora (como en [`INC-012`](../../ops/tickets/pendients/INC-012.md)). En herramientas como Jira, ServiceNow o GLPI esos enlaces se crean en la propia plataforma; en este repositorio (*Docs-as-Code*) se trazan en el bloque `## Metadatos` como se explica en [Documentación — Parte III](../documentation.md#parte-iii-flujos-operativos-dinámicos-y-trazabilidad-documental).

---

### 2. Priorización: Matriz de Impacto vs. Urgencia

Un SysAdmin no atiende tickets por orden de llegada (FIFO), sino evaluando dos variables:

* **Impacto:** ¿A cuántos usuarios, clientes o servicios críticos afecta el problema? (Bajo, Medio, Alto).
* **Urgencia:** ¿Qué tan rápido necesita el negocio una solución antes de sufrir pérdidas graves? (Baja, Media, Alta).

#### Matriz de Prioridad Resultante

| | **Urgencia Alta** (Detiene operación) | **Urgencia Media** (Existe solución temporal) | **Urgencia Baja** (Puede esperar) |
| :--- | :---: | :---: | :---: |
| **Impacto Alto** (Toda la plataforma / Producción) | **P1 — Crítica** | **P2 — Alta** | **P3 — Media** |
| **Impacto Medio** (Un módulo o grupo de usuarios) | **P2 — Alta** | **P3 — Media** | **P4 — Baja** |
| **Impacto Bajo** (Un solo usuario o entorno Dev) | **P3 — Media** | **P4 — Baja** | **P4 — Baja** |

---

### 3. Niveles de Severidad y SLA (Acuerdos de Nivel de Servicio)

El **SLA (*Service Level Agreement*)** es el compromiso de tiempo máximo para atender y resolver un ticket según su prioridad. Se mide con dos relojes distintos:

1. **Tiempo de Respuesta (FRT - *First Response Time*):** Tiempo máximo desde que entra el ticket hasta que un SysAdmin lo toma, lo clasifica y comienza el diagnóstico.
2. **Tiempo de Resolución (TTR - *Time to Resolution*):** Tiempo máximo hasta que el servicio vuelve a estar operativo (*workaround* o solución definitiva).

| Prioridad | Severidad | Tiempo de Respuesta | Tiempo de Resolución | Ejemplo práctico |
| :--- | :--- | :---: | :---: | :--- |
| **P1** | Crítica | ≤ 15 min | ≤ 2 horas | Caída total de producción o base de datos inaccesible. |
| **P2** | Alta | ≤ 30 min | ≤ 4 horas | Degradación grave de rendimiento o fallo en un servicio secundario. |
| **P3** | Media | ≤ 4 horas | ≤ 24 horas | Error no bloqueante o solicitud de servicio estándar (`REQ`). |
| **P4** | Baja | ≤ 24 horas | ≤ 72 horas | Consultas generales, mejoras cosméticas o mantenimiento menor. |

---

### 4. Ciclo de Vida de un Ticket

Todo ticket sigue un flujo de estados estandarizado desde su apertura hasta su cierre:

```text
[1. Nuevo] ──▶ [2. Clasificado / Asignado] ──▶ [3. En Progreso] ──▶ [5. Resuelto] ──▶ [6. Cerrado]
                                                     │   ▲
                                                     ▼   │
                                               [4. En Espera]
```

1. **Nuevo (`New`):** El ticket ingresa por reporte de usuario o automáticamente vía webhook desde el sistema de monitoreo.
2. **Clasificado / Asignado (`Triaged`):** Se valida si es `INC`, `REQ`, `PRB` o `CHG`, se asigna prioridad (`P1`–`P4`) y responsable.
3. **En Progreso (`In Progress`):** El administrador ejecuta el diagnóstico, aplica el **Runbook** o **SOP** correspondiente y registra avances en el ticket.
4. **En Espera (`Pending`):** El trabajo (y el reloj del SLA) se pausa porque se depende de información del usuario, aprobación de cambio o soporte de un tercero (ej. AWS o Cloudflare).
5. **Resuelto (`Resolved`):** El servicio fue restaurado o el requerimiento entregado. Se detiene el reloj de resolución del SLA.
6. **Cerrado (`Closed`):** Se confirma estabilidad, se documenta la solución en la **Bitácora de Turno** (o se abre un **Post-Mortem** si fue un `P1`/`P2`) y se archiva el ticket.

---

### 5. Buenas Prácticas al Gestionar Tickets

* **Un ticket, un problema:** Nunca mezclar dos fallas distintas en el mismo ticket; dificulta medir tiempos y buscar soluciones históricas.
* **Referencias cruzadas:** Siempre citar el ID del ticket (`#INC-402`, `#CHG-2026-19`) dentro de los commits de Git, las bitácoras de turno (`/ops/shift-logs`) y los Post-Mortem (`/ops/incidents`).
* **Cierre con evidencia:** Nunca cerrar un ticket escribiendo solo *"Solucionado"*. Indicar qué comando, configuración o verificación confirmó que el servicio volvió a operar con normalidad.
