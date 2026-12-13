# SOP-001: Respaldo de Datos Previo a Formateo o Mantenimiento Planificado

## Metadatos
* **ID / Caso:** `SOP-001` · `backup-pre-mantenimiento` (Flujo Bifurcado — Planificado `#REQ`)
* **Anterior:** N/A (solicitud planificada `#REQ`)
* **Siguiente:** Formateo/mantenimiento aprobado y registro en ticket `#REQ` / bitácora del turno
* **Relacionados:** [Herramienta: SystemRescue](../../tools/system-rescue.md), [`RB-003`: Extracción de emergencia en fallo de arranque (`#INC`)](../runbooks/RB-003-rescate-datos-fallo-sistema.md)

---

**Propósito y alcance**
* Estandarizar la extracción y verificación de información crítica de usuarios antes de ejecutar formateos, reinstalaciones de sistema operativo, cambios de disco o redimensionado de particiones en equipos de escritorio y notebooks.

**Prerrequisitos**
* Pendrive con **Ventoy** + ISO de **SystemRescue**.
* Disco externo USB de soporte con capacidad libre superior al volumen de datos a respaldar.
* Ticket de Solicitud de Servicio (`#REQ`) aprobado con el detalle de carpetas solicitadas por el usuario (por defecto: `Users/<usuario>/Desktop`, `Documents`, `Pictures`, `Downloads` y perfiles de navegador).

**Procedimiento estándar**
1. **Arranque y reconocimiento:** Iniciar el equipo desde Ventoy seleccionando `SystemRescue`. Identificar los dispositivos conectados mediante `lsblk -f`.
2. **Montaje de unidades:** Crear puntos de montaje y montar el disco del cliente y el disco externo USB:
   ```bash
   mkdir -p /mnt/origen /mnt/destino
   mount /dev/nvme0n1p3 /mnt/origen
   mount /dev/sdb1 /mnt/destino
   ```
3. **Transferencia de datos:** Ejecutar copia preservando atributos, timestamps y verificando progreso con `rsync`:
   ```bash
   rsync -avh --progress /mnt/origen/Users/<usuario>/ /mnt/destino/RESPALDO_<TICKET>_<FECHA>/
   ```
4. **Desmontaje seguro:** Vaciar búferes de escritura y desmontar ambos volúmenes antes de retirar el disco externo:
   ```bash
   sync
   umount /mnt/origen /mnt/destino
   ```

**Criterios de cierre / Auditoría**
* Verificar que el tamaño total (`du -sh`) y cantidad de archivos en `/mnt/destino/RESPALDO_<TICKET>_<FECHA>/` coincidan con el origen.
* Registrar la ruta exacta del respaldo y el tamaño transferido dentro del ticket `#REQ` correspondiente antes de iniciar el formateo.
