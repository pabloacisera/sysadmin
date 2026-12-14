## Documentación

En materia de documentación debemos diferenciar la documentación operativa, de la que usaremos para explicar o comprender la utilidad de una herramienta, una infraestructura, o una configuración.

Vamos a diferenciarlo no solo a nivel técnico sino también a nivel directorio, van a vivir en carpetas separadas.

Explicaciones, conceptos, esquemas, diagramas van a la carpeta `/docs`, documentación técnica como bitácoras, runbooks, o incidentes van a estar en `/ops` y dentro subcarpetas con cada categoría como por ejemplo `/ops/runbooks`, `/ops/incidents`, etc.

---

### Parte I: Documentación Operativa (`/ops`)

Son documentos vivos, accionables y orientados a la ejecución diaria, respuesta a fallos y trazabilidad de cambios.

#### 1. Bitácora (`shift log` o log de turno) — `/ops/shift-logs`

* **Concepto:** Es un registro cronológico de eventos, novedades, tareas realizadas y pendientes durante un turno o jornada.
* **Objetivo y función:** Garantizar la continuidad operativa entre turnos (traspaso de guardia) evitando pérdida de contexto sobre el estado real de la infraestructura.
* **Estructura del documento:**
  * `Encabezado`: Fecha, turno, administrador, sistemas/entornos cubiertos.
  * `Incidentes`: Hora, servicio afectado, estado actual.
  * `Tareas ejecutadas`: Reinicios, mantenimiento, configuraciones, despliegues.
  * `Pendientes y escalamientos`: Lo que quedó abierto, por resolver, quién lo toma, criterio de seguimiento.
* **Buenas prácticas:** Escribir hechos verificables con hora exacta y estado claro, evitar párrafos largos o ambigüedades como *"parece que se estabilizó"*, enlazar tickets o alertas correspondientes.
* **Ejemplo de redacción:**

> **Bitácora de Turno — 2026-12-10 | Turno Tarde (14:00 - 22:00 UTC-3)**  
> **Administrador:** Pablo  
> **Entornos cubiertos:** Producción (AWS EC2, Nginx, Cloudflare Tunnel)
>
> **Incidentes**
> * **16:12** — Alerta `HTTP 502 Bad Gateway` en `gestionmr.artisandevs.site`. Servicio de backend Node.js saturado por pico de consultas. Estado: **Resuelto (16:28)**.
>
> **Tareas ejecutadas**
> * **16:20** — Reinicio controlado del servicio `gestionmr.service` vía `systemctl restart` y limpieza de caché en Cloudflare.
> * **18:45** — Aplicación de parches de seguridad del kernel en instancia `ec2-prod-01` (sin reinicio requerido).
>
> **Pendientes y escalamientos**
> * **Ticket #INC-402:** Revisar índice lento en tabla `movimientos` de PostgreSQL detectado durante el pico de las 16:12. **Asignado a:** Equipo DBA / Turno mañana. **Criterio:** Analizar `pg_stat_statements` antes de las 11:00.

---

#### 2. Runbook (Guía de ejecución operativa) — `/ops/runbooks`

* **Concepto:** Procedimiento paso a paso, accionable y verificable para ejecutar una tarea específica o responder a una alerta o falla conocida.
* **Objetivo y función:** Permite que cualquier administrador (incluso bajo presión o sin conocer a fondo el sistema) ejecute acciones críticas de forma segura, estandarizada y sin improvisar.
* **Estructura del documento:**
  * `Metadatos`: ID, servicio afectado, severidad, tiempo estimado, permisos requeridos.
  * `Disparador (Trigger)`: Cuándo ejecutar este procedimiento (alerta exacta o síntoma).
  * `Verificaciones previas`: Comandos de diagnóstico antes de tocar nada.
  * `Pasos de ejecución`: Comandos exactos en orden secuencial.
  * `Validación`: Cómo confirmar que el problema se resolvió.
  * `Rollback (Reversión)`: Qué hacer si los pasos fallan o empeoran el estado.
* **Buenas prácticas:** Incluir comandos listos para copiar y pegar (evitando placeholders ambiguos), especificar el resultado esperado tras cada comando crítico y mantenerlo actualizado tras cada incidente.
* **Ejemplo de redacción:**

> **RB-014: Recuperación de Túnel Cloudflare caído en Producción**  
> **Servicio:** `cloudflared` | **Severidad:** Alta | **Tiempo est.:** 5 min
>
> **Disparador**
> * Alerta de monitoreo externo: `Error 1033 - Argo Tunnel error` o caída de conectividad hacia `artisandevs.site`.
>
> **1. Verificaciones previas**
> ```bash
> sudo systemctl status cloudflared
> journalctl -u cloudflared -n 30 --no-pager
> ```
>
> **2. Pasos de ejecución**
> * Reiniciar el demonio del túnel:
> ```bash
> sudo systemctl restart cloudflared
> ```
> * Si el estado sigue en `failed`, verificar conectividad saliente hacia los bordes de Cloudflare:
> ```bash
> nc -zv region1.v2.argotunnel.com 7844
> ```
>
> **3. Validación**
> * El comando `systemctl is-active cloudflared` debe devolver `active` y `curl -I https://gestionmr.artisandevs.site` debe retornar `HTTP/2 200`.
>
> **4. Rollback**
> * Si el binario actualizado falla tras un upgrade reciente, revertir paquete: `sudo apt install cloudflared=<version_anterior>` y reiniciar servicio.

---

#### 3. Post-Mortem (Informe de Incidente / RCA) — `/ops/incidents`

* **Concepto:** Análisis técnico retrospectivo y sin culpas (*blameless*) que documenta qué ocurrió durante una caída o degradación grave, por qué sucedió y cómo evitar que se repita.
* **Objetivo y función:** Transformar las fallas en mejoras estructurales de la infraestructura y los procesos, identificando la causa raíz (*Root Cause Analysis*).
* **Estructura del documento:**
  * `Resumen ejecutivo`: Impacto, duración total, servicios afectados.
  * `Línea de tiempo`: Secuencia cronológica exacta desde el inicio hasta la resolución.
  * `Causa raíz (RCA)`: Explicación técnica profunda del fallo.
  * `Qué funcionó bien / Qué falló`: Evaluación de detección y respuesta.
  * `Plan de acción`: Tareas preventivas con responsable y fecha límite.
* **Buenas prácticas:** Nunca señalar personas como causa raíz (ej. en vez de *"Juan borró la base de datos"*, escribir *"El script de limpieza carecía de confirmación de entorno y permisos restringidos"*).
* **Ejemplo de redacción:**

> **INC-2026-08: Caída de Nginx por agotamiento de inodos en `/var/log`**  
> **Fecha:** 2026-12-08 | **Duración:** 42 minutos | **Impacto:** 100% de peticiones HTTP rechazadas.
>
> **Línea de tiempo**
> * **09:10** — Nginx deja de escribir logs de acceso y rechaza nuevas conexiones.
> * **09:18** — Alerta de disponibilidad disparada.
> * **09:35** — Diagnóstico con `df -i` confirma 100% de inodos ocupados por archivos temporales de sesión antiguos.
> * **09:52** — Purga de archivos expirados y recarga de Nginx (`systemctl reload nginx`). Servicio restaurado.
>
> **Causa raíz**
> * El directorio `/var/lib/php/sessions` acumuló 1.2 millones de archivos pequeños porque el cron de recolección de basura estaba deshabilitado tras la última actualización del sistema operativo.
>
> **Acciones correctivas**
> 1. Configurar `logrotate` y tarea `systemd-tmpfiles` para purga diaria (Responsable: Pablo — Fecha: 2026-12-11).
> 2. Añadir alerta en monitoreo cuando el uso de inodos supere el 80% (Responsable: Pablo — Fecha: 2026-12-12).

---

#### 4. SOP (Procedimiento Operativo Estándar) — `/ops/sops`

* **Concepto:** Instructivo formal y recurrente para tareas administrativas planificadas (altas/bajas de usuarios, backups, rotación de certificados, provisión de servidores).
* **Objetivo y función:** Asegurar cumplimiento normativo, auditoría y calidad uniforme en operaciones rutinarias que no responden a emergencias.
* **Estructura del documento:**
  * `Propósito y alcance`: Qué cubre y a qué sistemas aplica.
  * `Prerrequisitos`: Accesos, herramientas y aprobaciones necesarias.
  * `Procedimiento estándar`: Fases detalladas de ejecución.
  * `Criterios de cierre / Auditoría`: Evidencia que debe quedar registrada.
* **Buenas prácticas:** Diferenciarlo del Runbook: el **SOP** es para gestión planificada del ciclo de vida (ej. *Dar de alta un nuevo servidor*); el **Runbook** es para operar o apagar incendios en producción (ej. *Mitigar ataque DDoS*).
* **Ejemplo de redacción:**

> **SOP-003: Alta de Nuevo Subdominio con SSL y Túnel Seguro**  
> **Alcance:** Dominios gestionados en GoDaddy + Cloudflare + Nginx.
>
> **Prerrequisitos**
> * Acceso administrativo a panel DNS de Cloudflare y acceso SSH `sudo` al host destino.
>
> **Procedimiento**
> 1. Crear registro `CNAME` en Cloudflare apuntando al UUID del túnel activo con proxy activado (nube naranja).
> 2. Declarar el `hostname` y el puerto interno (`http://localhost:PUERTO`) en `/etc/cloudflared/config.yml`.
> 3. Crear bloque `server` en `/etc/nginx/sites-available/<subdominio>` y habilitar enlace simbólico en `sites-enabled`.
> 4. Validar sintaxis con `sudo nginx -t` y recargar servicio.
>
> **Criterios de cierre**
> * Registrar el nuevo endpoint en el inventario de activos y verificar calificación A en SSL Labs.

---

#### 5. RFC / Registro de Cambio (Change Management) — `/ops/changes`

* **Concepto:** Documento de planificación y aprobación previa antes de aplicar modificaciones de riesgo en producción (migraciones, actualizaciones mayores, cambios de red).
* **Objetivo y función:** Evaluar riesgos, coordinar ventanas de mantenimiento y garantizar que exista un plan de vuelta atrás aprobado antes de tocar producción.
* **Estructura del documento:**
  * `Descripción del cambio`: Qué se va a modificar y por qué.
  * `Ventana de mantenimiento`: Fecha, hora de inicio y fin.
  * `Análisis de riesgo e impacto`: Servicios que sufrirán corte o degradación.
  * `Plan de implementación`: Pasos resumidos.
  * `Plan de Rollback`: Criterio exacto de aborto y pasos de reversión.
* **Buenas prácticas:** Definir siempre un **"Punto de no retorno"** o tiempo límite de ejecución (ej. *"Si a las 03:30 la migración no terminó, se aborta y se ejecuta rollback"*).
* **Ejemplo de redacción:**

> **CHG-2026-19: Actualización de PostgreSQL 15 a PostgreSQL 17**  
> **Ventana:** Domingo 2026-12-13, 02:00 a 04:00 UTC-3 | **Riesgo:** Alto
>
> **Impacto esperado**
> * Corte total de escritura y lectura en `gestionmr.artisandevs.site` durante 25 minutos.
>
> **Plan de implementación**
> 1. Activar página de mantenimiento en Cloudflare.
> 2. Generar snapshot de volumen EBS y dump lógico (`pg_dumpall`).
> 3. Ejecutar `pg_upgrade` y actualizar `postgresql.conf`.
>
> **Plan de Rollback (Criterio de aborto: 03:15 AM)**
> * Detener servicio PostgreSQL 17, restaurar volumen EBS desde snapshot previo e iniciar PostgreSQL 15.

---

### Parte II: Documentación de Arquitectura y Conocimiento (`/docs`)

Son documentos conceptuales, estructurales y de referencia que explican cómo está construida la plataforma y por qué se tomaron ciertas decisiones.

#### 6. Documentación de Arquitectura e Infraestructura — `/docs/architecture`

* **Concepto:** Visión global de los componentes del sistema, topología de red, flujos de datos y dependencias entre servicios.
* **Objetivo y función:** Permitir que cualquier ingeniero comprenda el mapa completo del sistema sin tener que leer archivos de configuración línea por línea.
* **Estructura del documento:**
  * `Visión general`: Propósito del sistema.
  * `Diagrama de componentes / red`: Esquema visual de tráfico y servidores.
  * `Inventario de componentes`: Tabla con hostnames, IPs, puertos y roles.
  * `Flujo de datos y seguridad`: Cómo entra el tráfico, dónde se cifra y dónde persisten los datos.
* **Buenas prácticas:** Mantener diagramas como código (Mermaid o PlantUML) dentro del mismo repositorio Markdown para que puedan versionarse con Git.
* **Ejemplo de redacción:**

> **Arquitectura de Producción — Plataforma Gestión MR**
>
> **Flujo de tráfico**
> El tráfico entrante de los usuarios llega a Cloudflare Edge (WAF + Terminación TLS), viaja cifrado a través de `cloudflared` hacia la instancia AWS EC2 sin exponer puertos públicos (`80/443`) en el Security Group, y es enrutado localmente por Nginx hacia el backend.
>
> | Componente | Tecnología | Puerto / Red | Rol |
> | :--- | :--- | :--- | :--- |
> | Edge / DNS | Cloudflare | 443 (Público) | Protección DDoS, SSL y túnel |
> | Reverse Proxy | Nginx | `127.0.0.1:8080` | Balanceo y cabeceras de seguridad |
> | Aplicación | Node.js | `127.0.0.1:3000` | API REST y lógica de negocio |
> | Base de datos | PostgreSQL | `127.0.0.1:5432` | Persistencia relacional |

---

#### 7. ADR (Architecture Decision Record) — `/docs/adr`

* **Concepto:** Registro breve e inmutable que documenta una decisión técnica importante, el contexto en el que se tomó, las alternativas evaluadas y sus consecuencias.
* **Objetivo y función:** Evitar el *"¿por qué configuraron esto así?"* meses después y prevenir que se vuelvan a debatir decisiones ya resueltas.
* **Estructura del documento:**
  * `Título y Estado`: Propuesto, Aceptado, Reemplazado por ADR-X.
  * `Contexto`: El problema o restricción técnica que obligó a decidir.
  * `Decisión`: La solución elegida.
  * `Alternativas descartadas`: Qué otras opciones se miraron y por qué no se usaron.
  * `Consecuencias`: Ventajas obtenidas y compromisos (*trade-offs*) aceptados.
* **Buenas prácticas:** Un ADR nunca se borra ni se reescribe si cambia la arquitectura; se crea un nuevo ADR que marca al anterior como *Reemplazado*.
* **Ejemplo de redacción:**

> **ADR-002: Uso de Cloudflare Tunnel en lugar de IP Elástica pública en AWS EC2**  
> **Estado:** Aceptado | **Fecha:** 2025-12-01
>
> **Contexto**
> Exponer directamente la instancia EC2 a internet requiere gestionar reglas de firewall estrictas, certificados Certbot con renovación periódica y asumir el costo fijo de una IPv4 pública en AWS.
>
> **Decisión**
> Implementar `cloudflared` como demonio saliente en la instancia EC2 y cerrar todos los puertos entrantes (`0.0.0.0/0`) en el Security Group de AWS.
>
> **Consecuencias**
> * **Positivas:** Se elimina la superficie de ataque directa por IP, se obtiene SSL automático y se reduce el costo mensual de AWS.
> * **Negativas:** Se introduce dependencia directa de la disponibilidad de la red de Cloudflare para el acceso HTTP.

---

#### 8. Guías de Herramientas y Configuración (How-To / Reference) — `/docs/guides`

* **Concepto:** Manuales internos que explican cómo está configurada una herramienta específica en la organización, ubicación de archivos clave, variables de entorno y convenciones propias.
* **Objetivo y función:** Acelerar el *onboarding* de nuevos administradores y servir como referencia rápida de rutas y parámetros personalizados.
* **Estructura del documento:**
  * `Propósito de la herramienta`: Para qué la usamos en nuestro entorno.
  * `Rutas críticas`: Dónde están los binarios, configs y logs.
  * `Variables de entorno / Parámetros clave`: Explicación de valores no estándar.
  * `Comandos frecuentes de consulta`: Comandos de solo lectura para inspección.
* **Buenas prácticas:** No copiar la documentación oficial del fabricante; documentar únicamente **nuestra** implementación, rutas y particularidades.
* **Ejemplo de redacción:**

> **Guía Interna de Nginx en Servidores Web**
>
> **Rutas críticas en nuestros servidores**
> * **Configuración global:** `/etc/nginx/nginx.conf` (ajustado `client_max_body_size 50M` para subida de documentos).
> * **Virtual Hosts activos:** `/etc/nginx/sites-enabled/`
> * **Logs de acceso y error:** `/var/log/nginx/artisandevs.access.log` y `artisandevs.error.log`.
>
> **Convenciones propias**
> * Todo bloque `server` debe incluir el snippet `include snippets/security-headers.conf;` para garantizar HSTS y protección contra clickjacking.

---

### Notas de Cierre y Siguientes Pasos

#### Diferencia clave: SOP vs. Runbook

Aunque ambos son procedimientos documentados dentro de `/ops`, cumplen funciones distintas según el momento y la naturaleza de la tarea:

| Criterio | SOP (Standard Operating Procedure) | Runbook |
| :--- | :--- | :--- |
| **¿Qué responde?** | *"¿Cuál es nuestra política y procedimiento estándar para gestionar este proceso?"* | *"¿Qué comandos exactos ejecuto ahora mismo ante este evento?"* |
| **Disparador** | **Planificado / Administrativo:** Una solicitud de negocio, auditoría, onboarding o ciclo de vida. | **Operativo / Técnico:** Una alerta de monitoreo, un fallo en vivo o una operación técnica puntual (ej. failover de BD). |
| **Nivel de detalle** | Incluye reglas, aprobaciones, roles, requisitos de seguridad y pasos generales. | Ultra táctico: comandos listos para copiar/pegar, outputs esperados y rollback inmediato. |
| **Ejemplo práctico** | **SOP:** *Cómo dar de alta un nuevo cliente en la plataforma* (validar contrato, crear usuario, configurar subdominio, registrar en inventario). | **Runbook:** *Qué hacer cuando la CPU de PostgreSQL supera el 95% durante 5 minutos* (ver queries activas, detener bloqueo, reiniciar pool). |

---

### Parte III: Flujos Operativos Dinámicos y Trazabilidad Documental

Un error común al estudiar documentación de infraestructura es pensar que existe una única secuencia rígida y lineal (por ejemplo, *"primero se escribe una Guía, después un SOP y por último un Runbook"*). **En la operación real esto no funciona así:** los flujos documentales son **dinámicos** y su punto de entrada, orden y combinación cambian según el desencadenante (*trigger*) que origina el trabajo.

> **Principio clave:** No memorices un orden fijo. El **desencadenante** define por qué documento empieza el flujo, la **necesidad operativa** define qué documentos lo siguen, y cada caso puede generar combinaciones distintas.

#### 1. Secuencia vs. Referencia vs. Guía (la regla para no confundirse)

Antes de recorrer las carpetas del repositorio —o de crear tu propia documentación—, tenés que distinguir tres conceptos que cumplen roles distintos:

| Concepto | Qué representa | Campo / Carpeta | ¿Marca orden temporal? | Ejemplo |
| :--- | :--- | :--- | :--- | :--- |
| **Secuencia** | La historia causal paso a paso **de un caso concreto**: qué se hizo primero y qué siguió después. | `Anterior` y `Siguiente` en `## Metadatos` (archivos en `ops/`, o entregables puntuales de un flujo) | **Sí** (relación 1-a-1 en cadena) | `INC-012` → `INC-2026-12` → `RB-002` → `Bitácora 2026-12-12` |
| **Referencia** | Apoyo transversal que sirve para muchos casos distintos (herramientas, estándares hermanos, manuales base). | `Relacionados` en `## Metadatos` | **No** (apoyo 1-a-N) | `RB-003` y `SOP-001` referencian a `tools/system-rescue.md` |
| **Guía** | Conocimiento general, atemporal y reutilizable sobre *cómo funciona o se diseña* un tema. | `docs/guides/` | **No** *(salvo que nazca como entregable de un flujo puntual)* | `software-installation.md` explica `.deb` vs `.tar.gz` en general |

> **Regla de oro (concreto vs. genérico):** `Anterior` y `Siguiente` solo conectan eslabones **del mismo caso concreto**. Una guía genérica (`docs/guides/`) o herramienta (`tools/`) se cita desde el documento concreto en **`Relacionados`**, pero nunca lleva `Siguiente` apuntando a un incidente o instalación puntual (porque sirve para muchos casos futuros).

#### 2. Cómo cambian los flujos según el desencadenante (combinaciones abiertas)

No existe una lista cerrada de caminos: las piezas (`Ticket`, `Runbook`, `Post-Mortem`, `SOP`, `Guía`, `Bitácora`) se combinan según qué disparó el trabajo. Por ejemplo:

* **Si el desencadenante es un problema / falla:** `Ticket (#INC)` → `Runbook` → `Post-Mortem` → `SOP` *(si hay que estandarizar una prevención)* → `Bitácora` *(o `Ticket` → `Post-Mortem` → `Runbook` → `Bitácora` si primero hubo que investigar la causa raíz).*
* **Si el desencadenante es una investigación técnica:** `SOP` *(prueba o estándar inicial)* → `Runbook` *(ejecución táctica validada)* → `Bitácora` *(o a la inversa: `Runbook` exploratorio → `SOP` para estandarizarlo → `Bitácora`).*
* **Si el desencadenante es una decisión administrativa:** `SOP` *(política/estándar definido)* → `Guía` *(manual para que el equipo aprenda a aplicarlo)* → `Bitácora` *(registro de entrada en vigencia).*
* **Si el desencadenante es una solicitud planificada (`#REQ`):** `Ticket (#REQ)` → `SOP` → `Bitácora`.

#### 3. Ejemplos reales ya presentes en este repositorio

Los siguientes 5 casos no son "los únicos 5 flujos posibles", sino **ejemplos reales de cómo se aplicó este criterio dinámico** en las carpetas del repo:

1. **Flujo Reactivo (Audio Realtek ALC887):**
   * *Desencadenante:* falla de audio tras arranque en frío (`#INC`).
   * *Secuencia real:* [INC-012](../ops/tickets/pendients/INC-012.md) → [INC-2026-12](../ops/incidents/inc-2026-12-audio-alc887.md) → [RB-002](../ops/runbooks/RB-002-audio-realtek-alc887.md) → [Bitácora 2026-12-12](../ops/shift-logs/2026-12-12.md).
   * *Referencia relacionada:* se añadió una advertencia en [audio-troubleshooting.md](./guides/audio-troubleshooting.md) (`Relacionados`) para evitar el uso de `speaker-test` con PulseAudio.

2. **Flujo Exploratorio / De lo táctico al estándar (Input Leap):**
   * *Desencadenante:* necesidad práctica de instalar Input Leap manualmente desde tarball y luego convertirlo en servicio estándar.
   * *Secuencia real:* [RB-004](../ops/runbooks/RB-004-instalacion-input-leap-tarball.md) → [SOP-003](../ops/sop/SOP-003-despliegue-servicio-user.md) → [SOP-004](../ops/sop/SOP-004-cliente-input-leap-windows.md) → [Bitácora 2026-12-13](../ops/shift-logs/2026-12-13.md).
   * *Referencia relacionada:* `RB-004` cita en `Relacionados` a la guía genérica [software-installation.md](./guides/software-installation.md).

3. **Flujo Diseño → Estandarización (VSCodium Web / `systemd`):**
   * *Desencadenante:* estandarizar como SOP reutilizable el servicio `systemd` diseñado dentro de una guía de arquitectura.
   * *Secuencia / origen:* [SOP-002](../ops/sop/SOP-002-despliegue-servicio-root.md) toma como referencia de diseño [self-hosting-web-services.md](./guides/self-hosting-web-services.md) y convive como estándar hermano con [SOP-003](../ops/sop/SOP-003-despliegue-servicio-user.md).

4. **Flujo Bifurcado por contexto (SystemRescue):**
   * *Desencadenante:* una misma herramienta (`tools/`) atiende dos realidades distintas según el tipo de ticket.
   * *Flujos independientes:* [SOP-001](../ops/sop/SOP-001-backup-pre-mantenimiento.md) (si es `#REQ` planificado) y [RB-003](../ops/runbooks/RB-003-rescate-datos-fallo-sistema.md) (si es `#INC` de emergencia). Ambos citan a [tools/system-rescue.md](../tools/system-rescue.md) en `Relacionados`.

5. **Flujo Referencia técnica → Estandarización (Bliss OS / GRUB):**
   * *Desencadenante:* convertir en procedimiento estándar el despliegue *Frugal Install* de Bliss OS documentado primero como guía de referencia.
   * *Secuencia / origen:* [SOP-005](../ops/sop/SOP-005-despliegue-bliss-os-grub.md) estandariza el método descrito en [bliss-os-x86-deployment.md](./guides/bliss-os-x86-deployment.md); la guía genérica solo cita al SOP en `Relacionados` y no lleva `Siguiente`.

```mermaid
flowchart LR
    T_INC["#INC / Falla real"] --> INC["Post-Mortem"] --> RB_A["Runbook"] --> LOG_A["Bitácora"]
    RB_B["Runbook (manual)"] --> SOP_B["SOP (estándar)"] --> LOG_B["Bitácora"]
    G_DIS["Guía de diseño (ref.)"] -.->|"extrae estándar"| SOP_C["SOP"]
    TOOL["Herramienta genérica (tools/)"] -.->|"ref. en #REQ"| SOP_D["SOP"]
    TOOL -.->|"ref. en #INC"| RB_D["Runbook"]
```

#### 4. Cómo diseñar y enlazar tu propio flujo (Método en 4 pasos)

Cuando tengas que documentar un caso nuevo o conectar dos o más documentos existentes en distintas áreas (`docs/`, `tools/`, `ops/`), seguí este orden para no improvisar ni romper la trazabilidad:

1. **Identificá el desencadenante y las piezas necesarias:** preguntate qué originó el trabajo (una falla, una investigación, una solicitud `#REQ` o una decisión administrativa) y qué tipos de documentos exige ese caso (sin inventar pasos innecesarios).
2. **Definí primero la secuencia real (`A → B → C`):** antes de editar enlaces, decidí cuál documento va primero, cuál va en medio y cuál cierra el flujo.
3. **Separá secuencia de referencias:**
   * Los documentos concretos de la cadena llevan **`Anterior`** y **`Siguiente`** en el bloque `## Metadatos` **al inicio** de cada archivo, apuntando solo al eslabón inmediato anterior y al inmediato siguiente.
   * Las guías genéricas (`docs/guides/`), herramientas (`tools/`) y documentos hermanos se colocan en **`Relacionados`**.
4. **Verificá la navegación completa:** abrí el primer archivo de tu flujo y comprobá que podés llegar hasta el último usando `Siguiente`, volver hasta el primero usando `Anterior`, y que todos los archivos nuevos quedaron indexados en `guide.md`.

De esta manera, sin importar por qué documento entre un administrador o estudiante, siempre puede interpretar el flujo completo hacia atrás (entender el *porqué*) y hacia adelante (saber *qué sigue*).

#### 5. En la industria real: qué es universal y qué es *Docs-as-Code*

Todo lo anterior refleja la práctica real de equipos SysAdmin, SRE e ITIL, aunque conviene conocer cómo cambian los nombres y herramientas según la empresa:

* **Lo universal en la industria:** separar la **base de conocimiento** (guías y fichas de herramientas) de los **procedimientos tácticos ante fallas**, los **estándares auditables**, los **post-mortems** sin culpas y el **traspaso de turno** (*shift handoff*); además de asumir que los flujos cambian según el desencadenante y que las guías genéricas son referencias (1-a-N), nunca pasos de un incidente concreto.
* **Variaciones de vocabulario:** muchas empresas llaman **Knowledge Base (KB / Wiki)** a lo que acá guardamos en `docs/guides/` y `tools/`, llaman **Playbook** al Runbook (o usan *Runbook* y *SOP* de forma similar), y **Shift Handoff** a la bitácora.
* **Cómo se vincula en empresas vs. este repo:** en organizaciones con herramientas como Jira + Confluence, ServiceNow o GLPI, el propio software enlaza `INC` ↔ `PRB` ↔ `CHG` ↔ artículos de KB. Cuando se trabaja con documentación pura en Git + Markdown (**Docs-as-Code**, muy común en equipos DevOps/SRE y laboratorios), no existe ese motor detrás: por eso usamos los campos `Anterior`, `Siguiente` y `Relacionados` en `## Metadatos` para mantener exactamente la misma trazabilidad.

#### Sistemas de Tickets Gratuitos / Open Source (Referencia)

Para conectar los incidentes, runbooks y bitácoras con una trazabilidad real, se utilizan sistemas de gestión de tickets. Entre las principales opciones gratuitas o de código abierto (*self-hosted*) destacan:

* **GLPI:** Muy completo para infraestructura IT; incluye gestión de tickets (ITIL), inventario de hardware/software y base de conocimiento.
* **Zammad:** Interfaz moderna, rápido de desplegar (Docker/Linux), con integración de correo, webhooks y API REST.
* **osTicket:** Clásico, ligero en PHP/MySQL, ideal para mesas de ayuda y soporte técnico básico.
* **Redmine:** Enfocado en gestión de proyectos y seguimiento de incidencias (*issues*), muy flexible para equipos técnicos.
* **GitHub Issues / GitLab Issues:** Alternativa gratuita en la nube ideal si toda la documentación `/docs` y `/ops` ya vive en un repositorio Git, permitiendo enlazar tickets directamente con commits y archivos Markdown.

> **Próxima lección:** Antes de avanzar con el despliegue y automatización de la infraestructura, estudiaremos en detalle [**ITSM, ITIL y Gestión de Tickets**](./itsm.md): la clasificación de tickets (Incidentes, Requerimientos, Problemas y Cambios), su ciclo de vida, niveles de severidad/SLA y su flujo de trabajo práctico.