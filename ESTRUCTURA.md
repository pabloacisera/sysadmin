# Estructura del repositorio

Este archivo define **dónde va cada cosa** y cómo agregar contenido nuevo sin romper la organización del curso.

Regla de oro: **no se borra contenido**. Si algo está mal ubicado, se mueve; si está mal redactado, se corrige. La información siempre se conserva.

## Mapa de carpetas

```text
sysadmin/
├── ESTRUCTURA.md          # este archivo: reglas de organización
├── guide.md               # índice del curso (qué se ve y en qué orden)
├── docs/                  # teoría y documentación conceptual
│   ├── guides/            # guías prácticas, how-to y referencia
│   ├── itsm.md            # ITSM, ITIL, tickets, SLA y procesos de soporte
│   └── network/           # ruta de estudio de redes
├── flow/                  # diagramas e índice de flujos de trazabilidad (un archivo por flujo)
├── ops/                   # documentación operativa real
│   ├── incidents/         # reportes post-mortem de incidentes
│   ├── runbooks/          # procedimientos paso a paso
│   ├── shift-logs/        # bitácoras de turno
│   ├── sop/               # procedimientos operativos estándar (SOP)
│   └── tickets/           # tickets operativos registrados
├── resources/             # imágenes ISO, instaladores y checksums de soporte
├── statics/               # imágenes/activos estáticos usados por la documentación
│   └── img/
├── tools/                 # documentación y referencia de herramientas SysAdmin
├── workshop/              # ejercicios que combinan varios temas
└── *.pdf                  # programa y material de apoyo
```

## Dónde va cada cosa

| Si el contenido es... | Va a... | Ejemplo actual |
|---|---|---|
| Teoría o lección del curso | `docs/` | `docs/documentation.md` |
| Guía práctica, how-to o referencia | `docs/guides/` | `docs/guides/software-installation.md` |
| Documentación de herramienta SysAdmin | `tools/` | `tools/github-cli.md` |
| Archivo de configuración real | junto a la guía o herramienta que lo explica | `docs/guides/self-hosting-web-services/` o `tools/<herramienta>/` |
| Runbook, SOP, incidente o bitácora real | `ops/<tipo>/` | `ops/runbooks/RB-001-x11-screen-capture.md` |
| Flujo de trazabilidad (diagrama + recorrido dinámico de un caso) | `flow/` | `flow/glpi-db-access-denied.md` |
| Imágenes ISO, instaladores y checksums | `resources/` | `resources/systemrescue-13.03-amd64.iso` |
| Capturas/imágenes usadas por guías o docs | `statics/img/` | `statics/img/inicio_glpi.png` |
| Taller o ejercicio integrador | `workshop/` | `workshop/taller_redes_lan_caddy_tailscale-v2.md` |
| Teoría de ITSM, ITIL, tickets o SLA | `docs/` (o `docs/itsm/` si crece a múltiples archivos) | `docs/itsm.md` |

## Cómo distinguir Tool vs. Guide vs. Runbook vs. SOP

| Carpeta | Pregunta que responde | Protagonista | Ejemplo real en el repo |
|---|---|---|---|
| `tools/` | **¿Qué es esta herramienta, para qué sirve y cómo se configura?** | **1 herramienta** | `tools/clonezilla.md`, `tools/memtest.md`, `tools/github-cli.md` |
| `docs/guides/` | **¿Cómo se hace, instala o diseña X en general?** | **1 tema o arquitectura** (puede combinar varias herramientas) | `docs/guides/self-hosting-web-services.md`, `docs/guides/audio-troubleshooting.md` |
| `ops/runbooks/` | **Pasó este fallo/alerta operativa: ¿qué comandos ejecuto y cómo valido/revierto?** | **1 incidente o tarea técnica reactiva** | `ops/runbooks/RB-003-rescate-datos-fallo-sistema.md`, `ops/runbooks/RB-002-audio-realtek-alc887.md` |
| `ops/sop/` | **¿Cuál es el procedimiento estándar planificado y su criterio de auditoría?** | **1 tarea rutinaria o planificada** (`#REQ`) | `ops/sop/SOP-001-backup-pre-mantenimiento.md` |

**Regla rápida al crear un archivo:**
1. ¿Explica **una herramienta** suelta (qué es, cuándo usarla, comandos, configs base)? → `tools/`
2. ¿Explica **cómo aprender o implementar un tema** de forma general? → `docs/guides/`
3. ¿Tiene **Disparador + Verificaciones + Pasos exactos + Validación + Rollback** ante un fallo o intervención real? → `ops/runbooks/`
4. ¿Es un **procedimiento estándar planificado** con prerrequisitos y criterios de cierre/auditoría? → `ops/sop/`

> **Ejemplo de cómo conviven sin duplicarse:** `tools/system-rescue.md` explica qué es SystemRescue y sus comandos de disco; `ops/runbooks/RB-003-rescate-datos-fallo-sistema.md` lo usa en un paso a paso de emergencia cuando un equipo no bootea; y `ops/sop/SOP-001-backup-pre-mantenimiento.md` lo usa en un respaldo planificado antes de formatear.

## Qué es y qué no es una configuración

Una **configuración** es un archivo que el sistema o una herramienta lee directamente:

- `vscodium-web.service`
- `Caddyfile`
- `nginx.conf`
- `.xbindkeysrc`
- `.bashrc`

Una **guía** explica cómo instalar, configurar, usar o reparar algo. No es una configuración aunque incluya fragmentos de configuración.

Por eso:

- `github-cli.md` es documentación de herramienta → `tools/`.
- `system-rescue.md` es documentación de herramienta → `tools/`.
- `software-installation.md` es una guía → `docs/guides/`.
- `audio-troubleshooting.md` es una guía → `docs/guides/`.
- `RB-001-x11-screen-capture.md` es un runbook → `ops/runbooks/`.
- Un `Caddyfile` real iría junto a la guía de auto-hospedaje, no en una carpeta `utils`.

## Reglas

1. **Una sola casa canónica por contenido.** Si un tema se usa en dos lugares, vive en un solo archivo y se enlaza desde el otro.
2. **No crear carpetas vacías.** Se crea la carpeta cuando existe el primer archivo real.
3. **No borrar información.** Solo se mueve, se corrige o se redistribuye. Si un archivo se divide, su contenido se conserva en los archivos resultantes.
4. **Nombres en minúsculas y `kebab-case`.** Sin espacios, paréntesis ni tildes en archivos nuevos.
5. **Todo archivo nuevo se agrega a `guide.md`.** El índice es la fuente de verdad del recorrido del curso.
6. **Teoría vs. operación.** `docs/` explica; `ops/` ejecuta. No mezclar un runbook real con una lección teórica.
7. **Config junto a su guía o herramienta.** La explicación y el archivo que se copia deben estar cerca para no desincronizarse.
8. **Datos sensibles.** Si el repo es público, `ops/` y las configs no deben tener IPs reales, tokens, contraseñas ni hostnames internos.
9. **ID único igual al prefijo de archivo.** Si el archivo es `RB-002-...` o `SOP-003-...`, su título e ID internos deben coincidir exactamente (`# RB-002:`, `# SOP-003:`). Al renombrar, actualizar todas sus referencias y usar `git mv`.
10. **Flujo y metadatos explícitos (`Anterior` / `Siguiente` vs. `Relacionados`).** Cuando dos o más documentos concretos tratan un mismo tema o caso, primero se define el flujo correcto (cuál va primero y cuál después) y luego se registran `Anterior` y `Siguiente` dentro de `## Metadatos` **al inicio** de cada documento de la cadena. Las guías genéricas (`docs/guides/`) y herramientas (`tools/`) se citan en `Relacionados` desde el documento concreto, sin poner `Siguiente` desde lo genérico hacia casos particulares (ver `docs/documentation.md`, Parte III).
11. **Flujos en `flow/`.** Cuando exista una cadena de resolución/despliegue con trazabilidad, crear o actualizar un archivo en `flow/` con el diagrama y el flujo dinámico (paso → evidencia). `flow/` indexa y conecta artefactos existentes; no reemplaza el contenido técnico de `ops/`/`docs/`.

## Cómo agregar contenido nuevo

### Nueva lección de teoría

1. Crear el `.md` en `docs/`.
2. Agregarlo a `guide.md`.
3. Si la lección crece demasiado, separarla en `docs/<tema>/` con un `README.md` como índice.

### Nueva guía práctica

1. Crear el `.md` en `docs/guides/`.
2. Si incluye archivos de configuración reutilizables, crear `docs/guides/<tema>/` y poner ahí el `README.md` y las configs.
3. Agregarla a `guide.md`.

### Nueva herramienta

1. Crear el `.md` en `tools/` (en minúsculas y `kebab-case`).
2. Si incluye archivos de configuración reutilizables, crear `tools/<herramienta>/` y poner ahí el `README.md` y las configs.
3. Agregarla a `guide.md` en la sección `__Herramientas (tools)__:`.

### Nuevo runbook

1. Crear el archivo en `ops/runbooks/`.
2. Usar la estructura de runbook (abajo).
3. Agregarlo a `guide.md` si es parte del material del curso.

### Nuevo SOP

1. Crear el archivo en `ops/sop/`.
2. Usar la estructura de SOP (abajo).
3. Agregarlo a `guide.md` si es parte del material del curso.

### Nuevo taller

1. Crear el archivo en `workshop/`.
2. Agregarlo a `guide.md`.

### Nuevo contenido de ITSM, SLA o proceso teórico

1. Agregarlo en `docs/itsm.md` (o crear `docs/itsm/` si crece a múltiples archivos, y `ops/tickets/` para tickets operativos reales).
2. Agregarlo a `guide.md`.

### Cómo conectar documentos de distintas áreas sobre un mismo tema

1. **Establecer el flujo correcto:** identificar los archivos concretos que forman el caso en `ops/` y definir cuál va primero, cuál va en medio y cuál va después según cómo ocurre el problema o procedimiento real.
2. **Actualizar metadatos al inicio de cada archivo concreto:** agregar `Anterior` y `Siguiente` en el bloque `## Metadatos` apuntando al eslabón inmediato de la cadena; si el procedimiento se apoya en una guía genérica (`docs/guides/`) o herramienta (`tools/`), citarla en `Relacionados` (desde lo concreto hacia lo genérico, nunca poniendo `Siguiente` en la guía genérica).

## Estructura mínima de un runbook

```text
# RB-XXX: Título

## Metadatos
ID, Caso/Tema, Servicio afectado, Severidad, Tiempo estimado, Permisos, Anterior, Siguiente, Relacionados

## Disparador
Cuándo ejecutar este procedimiento

## Verificaciones previas
Comandos de diagnóstico antes de tocar nada

## Pasos de ejecución
Comandos exactos, en orden

## Validación
Cómo confirmar que funcionó

## Rollback
Cómo revertir si algo falla

## Problemas conocidos
Casos ya vistos y su solución
```

Ejemplo real: `ops/runbooks/RB-001-x11-screen-capture.md`.

## Estructura mínima de un SOP

```text
# SOP-XXX: Título

## Metadatos
ID, Caso/Tema, Alcance, Anterior, Siguiente, Relacionados

## Propósito y alcance
Qué cubre y a qué sistemas aplica

## Prerrequisitos
Accesos, herramientas y aprobaciones

## Procedimiento
Fases detalladas de ejecución

## Criterios de cierre / Auditoría
Evidencia que debe quedar registrada
```

## Checklist antes de crear un archivo

1. ¿Es teoría, guía, herramienta, runbook, SOP, taller o ITSM?
2. ¿Ya existe un archivo que cubre lo mismo?
3. ¿Está en la carpeta correcta según la tabla de arriba?
4. ¿El nombre es claro y en `kebab-case`?
5. ¿Lo agregué a `guide.md`?
6. ¿Tiene datos sensibles que deban sanitizarse?
7. ¿Coincide el ID interno con el nombre del archivo?
8. Si se conecta con otros documentos de distintas áreas, ¿definí primero el flujo correcto y actualicé `Anterior` y `Siguiente` en los metadatos al inicio de todos los archivos involucrados?
