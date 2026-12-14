# Actualización del PATH del shell para OpenCode (Bash)

## Metadatos
* **Categoría:** `docs/guides/` · Shell / Entorno de usuario
* **Alcance:** Sesiones Bash en Debian donde el binario de `opencode` vive en `~/.opencode/bin` y no está en el `PATH`.

---

## Propósito

Dejar disponible el comando `opencode` en cualquier terminal sin tener que escribir la ruta completa, de forma temporal (solo la sesión actual) o permanente (persistida en `~/.bashrc`).

## 1. Prueba temporal (solo la terminal actual)

```bash
export PATH="$HOME/.opencode/bin:$PATH"
```

> **Importante:** este `export` se pierde al cerrar la terminal. Sirve únicamente para validar que el binario funciona antes de persistirlo.

## 2. Persistencia permanente en Bash

Agregar la misma línea al final de `~/.bashrc` y recargar el archivo:

```bash
echo 'export PATH="$HOME/.opencode/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### Evitar duplicados

Antes de agregar la línea, verificar que no exista ya:

```bash
grep -n 'opencode/bin' ~/.bashrc
```

Si devuelve una coincidencia, no volver a ejecutar el `echo`; basta con `source ~/.bashrc` o abrir una terminal nueva.

## 3. Verificación

```bash
ls -la ~/.opencode/bin
command -v opencode
echo "$PATH" | tr ':' '\n' | grep opencode
```

* `ls -la` confirma que el binario existe y cómo está enlazado (símbolo o archivo real).
* `command -v opencode` debe devolver la ruta dentro de `~/.opencode/bin`.
* El último comando confirma que el directorio quedó efectivamente en el `PATH`.

## 4. Rollback

Si la línea quedó mal escrita o duplicada, editar `~/.bashrc`, eliminar la línea `export PATH="$HOME/.opencode/bin:$PATH"` y recargar:

```bash
nano ~/.bashrc
source ~/.bashrc
```
