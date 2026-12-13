# RB-003: Extracción de Emergencia de Datos en Equipo sin Arranque o Disco Degradado

## Metadatos
* **ID / Caso:** `RB-003` · `rescate-datos` (Flujo Bifurcado — Emergencia `#INC`)
* **Servicio:** Estaciones de trabajo / Servidores locales | **Severidad:** Alta | **Tiempo est.:** 30 - 90 min | **Permisos:** Acceso físico + Root en Live
* **Anterior:** N/A (incidente de arranque o disco degradado `#INC`)
* **Siguiente:** Entrega de datos rescatados y registro en ticket `#INC` / bitácora del turno
* **Relacionados:** [Herramienta: SystemRescue](../../tools/system-rescue.md), [`SOP-001`: Respaldo previo a mantenimiento planificado (`#REQ`)](../sop/SOP-001-backup-pre-mantenimiento.md)

**Disparador (Trigger)**
* Incidente (`#INC`) por sistema operativo corrupto que no bootea, bucle de reparación automática o alertas SMART críticas donde es prioritario salvar información antes de intentar reparar el arranque o reemplazar el disco.

**1. Verificaciones previas**
* Arrancar desde Ventoy (`SystemRescue`) e inspeccionar estado de discos sin montar aún ninguna partición:
```bash
lsblk -f
dmesg | grep -iE "error|fail|nvme|ata"
smartctl -H /dev/sda
```

**2. Pasos de ejecución**
* **Paso A — Montar disco afectado en modo estrictamente Solo Lectura (`ro`):**
```bash
mkdir -p /mnt/origen /mnt/destino
mount -o ro,noload /dev/sda2 /mnt/origen
```
*(Si el volumen tiene BitLocker, desbloquear primero con `dislocker -V /dev/sda2 -p<CLAVE_48_DIGITOS> -- /mnt/bitlocker` y luego ejecutar `mount -o ro /mnt/bitlocker/dislocker-file /mnt/origen`).*

* **Paso B — Conectar disco externo USB y montarlo en escritura:**
```bash
mount /dev/sdb1 /mnt/destino
```

* **Paso C — Extraer datos tolerando errores de lectura (`--ignore-errors`):**
```bash
rsync -avh --progress --ignore-errors /mnt/origen/Users/ /mnt/destino/RESCATE_INC_<ID>/
```
*(Alternativa por red si no hay disco USB disponible: `scp -r /mnt/origen/Users/ usuario@192.168.1.50:/backups/RESCATE_INC_<ID>/`).*

* **Paso D — Desmontar unidades y apagar antes de manipular hardware:**
```bash
sync && umount -l /mnt/origen /mnt/destino
poweroff
```

**3. Validación**
* Confirmar en otro equipo operativo que los archivos críticos dentro de `RESCATE_INC_<ID>/` abren correctamente y no están corruptos.

**4. Rollback (Reversión / Contingencia)**
* Si `mount` falla por sistema de archivos severamente dañado o sectores ilegibles que congelan `rsync`, **detener inmediatamente la copia** (`Ctrl+C`), desmontar `/mnt/origen` y clonar el disco a nivel de bloques hacia una imagen con `ddrescue /dev/sda /mnt/destino/disco.img /mnt/destino/mapa.log` antes de intentar cualquier recuperación lógica.
