# tar

`tar` (*Tape ARchive*) es una herramienta de Linux/Unix para **agrupar** archivos y directorios en un solo archivo (un *tarball*). Se usa mucho en administración de sistemas para mover paquetes de archivos, hacer respaldos simples, distribuir configuraciones y revisar contenidos antes de extraerlos.

> Aclaración: `tar` agrupa; la compresión la hace normalmente otra herramienta (`gzip`, `xz`, `zstd`, etc.). Ver [Glosario](../docs/glosario.md#términos).

## Cuándo usarlo (contexto SysAdmin)

- Empaquetar logs, configuraciones o evidencias para adjuntar a un ticket/incidente.
- Hacer un respaldo rápido de un directorio antes de un cambio (ver [SOP-001](../ops/sop/SOP-001-backup-pre-mantenimiento.md)).
- Transferir un árbol de directorios entre equipos (por SSH, pendrive, etc.).
- Inspeccionar un paquete recibido antes de extraerlo.
- Excluir basura (`node_modules`, `.git`, logs) al generar un paquete.

No es una solución de backup empresarial completa por sí sola: para backups serios también importan versionado, cifrado, verificación, retención y pruebas de restore.

## Opciones principales

| Opción | Significado | Qué hace |
|---|---|---|
| `-c` | create | Crea un archivo tar |
| `-x` | extract | Extrae contenido |
| `-t` | list | Lista contenido |
| `-v` | verbose | Muestra archivos procesados |
| `-f` | file | Indica el nombre del archivo tar |
| `-z` | gzip | Usa compresión gzip |
| `-j` | bzip2 | Usa compresión bzip2 |
| `-J` | xz | Usa compresión xz |
| `-C` | change dir | Extrae/lee desde un directorio destino/base |
| `--exclude` | excluir | Omite rutas/patrones al crear |
| `-p` | preserve permissions | Preserva permisos al extraer (útil como root) |
| `--numeric-owner` | propietarios numéricos | Útil al restaurar sistemas (evita mapear nombres) |

Regla para recordar: `c` crear, `x` extraer, `t` listar, `f` archivo.

## Comprimir / empaquetar

### TAR sin compresión

```bash
tar -cvf backup.tar carpeta/
```

- `-c`: crear.
- `-v`: mostrar archivos.
- `-f`: nombre del archivo.

Resultado: `backup.tar`.

### GZIP (`.tar.gz` / `.tgz`)

```bash
tar -czvf backup.tar.gz carpeta/
# equivalente
tar -czvf backup.tgz carpeta/
```

Rápido y muy compatible.

### BZIP2 (`.tar.bz2`)

```bash
tar -cjvf backup.tar.bz2 carpeta/
```

Comprime más que gzip en algunos casos, pero suele ser más lento. Hoy está menos elegido para flujos nuevos.

### XZ (`.tar.xz`)

```bash
tar -cJvf backup.tar.xz carpeta/
```

Buena compresión, pero más lento (especialmente al comprimir).

### Zstandard (`.tar.zst`) — recomendado en muchos flujos modernos

```bash
tar --zstd -cvf backup.tar.zst carpeta/
```

`zstd` ofrece muy buen balance velocidad/compresión y suele ser excelente para backups y transferencia interna. Requiere soporte de `zstd`/tar reciente (común en distros actuales).

### LZ4 (`.tar.lz4`) — prioridad velocidad

```bash
tar --lz4 -cvf backup.tar.lz4 carpeta/
```

Muy rápido, comprime menos. Útil cuando el cuello de botella es CPU/tiempo y no el tamaño.

## Descomprimir / extraer

### Extraer según formato

```bash
tar -xvf  backup.tar
tar -xzvf backup.tar.gz
tar -xjvf backup.tar.bz2
tar -xJvf backup.tar.xz
tar --zstd -xvf backup.tar.zst
tar --lz4  -xvf backup.tar.lz4
```

En GNU tar moderno, muchas veces basta con:

```bash
tar -xvf backup.tar.gz
```

GNU tar detecta el algoritmo por el contenido/opciones comunes; igual, explicitar `-z/-j/-J` (o `--zstd`) es más claro en scripts.

### Extraer en un directorio específico

```bash
mkdir -p /tmp/restore
tar -xzvf backup.tar.gz -C /tmp/restore/
```

El directorio destino debe existir.

### Extraer un archivo o directorio específico

```bash
tar -xvf backup.tar archivo.txt
tar -xvf backup.tar carpeta/config/
tar -xzvf backup.tar.gz carpeta/config.conf
```

El nombre/ruta debe coincidir con lo que muestra el listado (`tar -tvf`).

## Investigar un tar sin extraer

Antes de extraer un archivo desconocido, inspeccionar.

```bash
file backup.tar.gz           # identifica tipo
tar -tvf backup.tar          # lista contenido
tar -tzvf backup.tar.gz      # lista tar.gz
```

Ejemplo de salida:

```text
drwxr-xr-x usuario/grupo    0 2026-12-20 10:00 carpeta/
-rw-r--r-- usuario/grupo 1024 2026-12-20 10:01 carpeta/archivo.txt
```

Campos útiles: permisos, dueño/grupo, tamaño, fecha y ruta.

Buscar dentro del listado:

```bash
tar -tzf backup.tar.gz | grep "config.conf"
tar -tzf backup.tar.gz | grep '\.conf$'
tar -tzf backup.tar.gz | grep "database"
tar -tzf backup.tar.gz | head
tar -tzf backup.tar.gz | tail
tar -tzf backup.tar.gz | wc -l
```

### Revisar rutas peligrosas (path traversal)

```bash
tar -tzf backup.tar.gz | grep '\.\./'
```

Si aparecen rutas con `../` o rutas absolutas inesperadas, no extraer a ciegas: pueden sobrescribir archivos fuera del directorio destino (*path traversal/tar slip*).

## Excluir archivos al comprimir

```bash
tar -czvf backup.tar.gz proyecto/ --exclude='proyecto/node_modules'

tar -czvf backup.tar.gz proyecto/ --exclude='*.log'

tar -czvf backup.tar.gz proyecto/ \
  --exclude='*.log' \
  --exclude='node_modules' \
  --exclude='.git'
```

Consejo: probar primero con `-tvf`/listado en seco mental o crear y listar; revisar que no se filtraron secretos (`.env`, claves privadas).

## Formatos de compresión: diferencias y cuándo usar

| Formato | Extensión común | Velocidad compresión | Compresión | Velocidad descompresión | Uso típico |
|---|---|---|---|---|---|
| sin compresión | `.tar` | muy alta | ninguna | muy alta | ya está comprimido (imágenes), o se prioriza velocidad |
| gzip | `.tar.gz`, `.tgz` | alta | media | alta | compatibilidad máxima, scripts, paquetes, logs |
| bzip2 | `.tar.bz2` | baja/media | media-alta | media | legado; menos común en flujos nuevos |
| xz | `.tar.xz` | baja | alta | media | distribución de software/source tarballs donde importa el tamaño |
| zstd | `.tar.zst` | muy alta (ajustable) | media-alta (ajustable) | muy alta | backups modernos, artefactos internos, buen balance |
| lz4 | `.tar.lz4` | altísima | baja/media | altísima | snapshots rápidos, transferencia local, cuando manda CPU/tiempo |

Notas prácticas:

- **Compatibilidad:** `gzip` es el "mínimo común denominador". Casi cualquier sistema lo tiene.
- **Distribución:** muchos proyectos publican `.tar.gz` y/o `.tar.xz` (xz ahorra ancho de banda/espacio).
- **Backups internos/modernos:** `zstd` suele ser la mejor opción por balance; permite niveles (`--zstd -19` más chico/lento, por defecto rápido).
- **Sistemas viejos:** puede no haber `zstd` instalado; validar antes de estandarizar.
- **Archivos ya comprimidos:** JPG, PNG, MP4, ZIP, paquetes ya comprimidos no mejoran mucho; a veces conviene `.tar` a secas.

### ¿Cuál se usa "empresarialmente"?

No hay uno único; depende del objetivo:

- **Compatibilidad/operación general:** `gzip` (`.tar.gz`) sigue siendo muy común.
- **Distribución de releases/source:** `tar.gz` y `tar.xz` son muy habituales.
- **Backups y almacenamiento moderno:** `zstd` ganó mucha adopción por su velocidad y buena ratio (especialmente en Linux moderno, contenedores, backups incrementales/herramientas que lo integran).
- **Alto rendimiento/tiempo real:** `lz4`.
- **Legacy:** `bzip2` se ve, pero no suele ser primera elección.

Regla simple: si no sabés el entorno destino, `tar.gz`; si controlás ambos extremos y querés buen balance, `zstd`; si importa mucho el tamaño y no la velocidad de compresión, `xz`.

## Alternativas a tar+compresor

`tar` no es el único formato. Según el caso conviene otro:

| Herramienta/formato | Cuándo aparece |
|---|---|
| `zip` / `unzip` | Intercambio con Windows; comprime y empaqueta en un solo formato |
| `7z` (`p7zip`) | Buena compresión; común en escritorio/Windows |
| `cpio` | Initramfs, RPM payloads, flujos específicos |
| `rsync` | Copia/sincronización incremental (no es archivo empaquetado) |
| Herramientas de backup (restic/borg/etc.) | Backups reales: deduplicación, cifrado, snapshots, verificación |

## Buenas prácticas de SysAdmin

- Nombrar con fecha y host: `etc-web01-2026-12-23.tar.gz`.
- Guardar hash cuando el archivo se transfiere: `sha256sum backup.tar.gz > backup.tar.gz.sha256`.
- Listar contenido antes de extraer (`-tvf`).
- No extraer como root archivos no confiables.
- Verificar permisos/owners al restaurar (`-p`, `--numeric-owner` según caso).
- Probar el restore: un backup que no se probó es una promesa, no una garantía.
- Para backups recurrentes, definir retención y almacenamiento fuera del mismo disco (ver [SOP-001](../ops/sop/SOP-001-backup-pre-mantenimiento.md)).

## Comandos útiles (resumen)

| Necesidad | Comando |
|---|---|
| Crear TAR | `tar -cvf backup.tar carpeta/` |
| Crear TAR.GZ | `tar -czvf backup.tar.gz carpeta/` |
| Crear TAR.XZ | `tar -cJvf backup.tar.xz carpeta/` |
| Crear TAR.ZST | `tar --zstd -cvf backup.tar.zst carpeta/` |
| Extraer TAR.GZ | `tar -xzvf backup.tar.gz` |
| Listar contenido | `tar -tvf backup.tar` |
| Listar TAR.GZ | `tar -tzvf backup.tar.gz` |
| Extraer en otra ruta | `tar -xvf backup.tar -C /tmp/` |
| Buscar un archivo | `tar -tzf backup.tar.gz \| grep archivo` |
| Contar elementos | `tar -tzf backup.tar.gz \| wc -l` |
| Identificar formato | `file backup.tar.gz` |

## Ejercicio práctico

```bash
mkdir -p practica/{documentos,logs,config}
touch practica/documentos/informe.txt
touch practica/logs/sistema.log
touch practica/config/app.conf

# crear
tar -czvf practica.tar.gz practica/

# investigar
tar -tzvf practica.tar.gz
tar -tzf practica.tar.gz | grep app.conf

# extraer en otro directorio
mkdir -p recuperacion
tar -xzvf practica.tar.gz -C recuperacion/
find recuperacion/ -type f

# crear excluyendo logs
tar -czvf practica_sin_logs.tar.gz practica/ --exclude='practica/logs'
tar -tzvf practica_sin_logs.tar.gz
```

## Relacionados

- [SOP-001: Respaldo de datos previo a formateo o mantenimiento planificado](../ops/sop/SOP-001-backup-pre-mantenimiento.md)
- [Glosario](../docs/glosario.md#términos)
