# AGENTS.md — Reglas de trabajo del repositorio

## Contexto
- Este repo es un curso incremental de SysAdmin (N1→N2, de cero a operación real). El recorrido se sigue por `guide.md`; el programa está en el PDF del root.
- La organización y convenciones del repo están definidas en `ESTRUCTURA.md` (fuente de verdad). Este archivo resume cómo debe trabajar el CLI/agente sin duplicar esa referencia.
- Separación de roles: `docs/` explica (teoría/guías), `tools/` referencia de herramienta, `ops/` operación real (runbooks/SOP/incidentes/bitácoras/tickets), `flow/` trazabilidad. No mezclar roles.

## Antes de crear o modificar
- Leer `ESTRUCTURA.md` y `guide.md`; revisar si ya existe contenido equivalente antes de crear uno nuevo.
- **PROHIBIDO borrar (invocable):** nunca borrar archivos, carpetas, contenido, líneas ni entradas (ni con `rm`, `git rm`, `git restore`, `git clean`, `git reset --hard`, ni de ninguna otra forma) a menos que el usuario lo pida de forma **expresa y explícita** para ese caso concreto. Si parece necesario borrar algo, detenerse, informar qué y por qué, y esperar autorización. Por defecto: mover, corregir o redistribuir conservando el contenido; nunca eliminar.
- No crear carpetas vacías. No tocar archivos no relacionados con la tarea.
- No incluir datos sensibles (IPs reales, tokens, contraseñas, hostnames internos).

## Ubicación y formato
- Ubicar cada contenido según la tabla de `ESTRUCTURA.md` (`docs/`, `docs/guides/`, `tools/`, `ops/<tipo>/`, `flow/`, etc.).
- Nombres de archivos nuevos en minúsculas y `kebab-case` (sin espacios, tildes ni paréntesis).
- El ID interno debe coincidir con el prefijo del archivo (ej. `RB-002-...` → `# RB-002:`, `SOP-003-...` → `# SOP-003:`). Al renombrar, usar `git mv` y actualizar referencias.
- Runbook: incluir Metadatos, Disparador, Verificaciones previas, Pasos de ejecución, Validación, Rollback, Problemas conocidos (ver plantilla en `ESTRUCTURA.md`).
- SOP: incluir Metadatos, Propósito y alcance, Prerrequisitos, Procedimiento, Criterios de cierre/auditoría.
- Configuraciones reales (ej. `Caddyfile`, `.service`, `nginx.conf`) van junto a la guía o herramienta que las explica, no sueltas.

## Trazabilidad e índices
- Todo archivo nuevo se agrega a `guide.md` en la sección correspondiente.
- Si hay cadena operativa entre documentos concretos, definir el flujo y actualizar `Anterior` / `Siguiente` en metadatos (y `Relacionados` hacia guías/tools genéricas), según regla 10 de `ESTRUCTURA.md`.
- Cuando exista una cadena de resolución/despliegue con trazabilidad, crear o actualizar el flujo en `flow/` y su índice `flow/README.md`.

## Glosario (obligatorio antes de commit)
- Glosario canónico: `docs/glosario.md` (fuente única de definiciones).
- Antes de commitear archivos nuevos o modificados: revisar los términos técnicos nuevos o ambiguos que aparecen; si falta alguno o cambió su significado, actualizar `docs/glosario.md` en el mismo cambio.
- En los documentos, al primer uso de un término que pueda trabar la comprensión, agregar una aclaración breve en lenguaje simple y enlazar al glosario (sin copiar definiciones largas en cada archivo).

## Commits (convención del repo)
- Usar mensajes claros en español, con prefijo por área cuando aplique (convención observada en git):
  - `docs(guides): ...`, `docs(tools): ...`, `docs(flow): ...`, `docs: ...`
  - `ops(runbooks): ...`, `ops(sop): ...`, `ops(incidents): ...`
  - `fix: ...` para correcciones puntuales.
- Incluir en el mismo commit los índices/metadatos afectados (`guide.md`, `flow/README.md`, referencias) cuando corresponda.
- Antes de commitear: revisar `git status` y `git diff`; no incluir cambios no relacionados.
