# Clonezilla: Qué es, para qué sirve y cuándo NO usarlo

**Clonezilla** es una herramienta de clonación y creación de imágenes de disco a nivel de bloques. Saca una **"foto exacta"** de un disco duro o partición completa (sistema operativo, programas, configuraciones y archivos todo junto).

---

## ✅ Para qué SÍ sirve
* **Migrar a un disco nuevo (HDD a SSD):** Pasar todo el entorno de un cliente a un disco nuevo sin tener que reinstalar el sistema operativo ni los programas.
* **Respaldo completo de emergencia ("Plan B"):** Guardar una imagen exacta del disco antes de una actualización crítica o cambio riesgoso. Si algo sale mal, se restaura y la PC vuelve a su estado original en minutos.
* **Despliegue masivo:** Clonar una misma configuración base en múltiples equipos iguales (ideal para aulas, oficinas o talleres).
* **Recuperación ante fallos de sistema:** Restaurar una máquina entera rápidamente cuando el sistema operativo se corrompe, usando una imagen limpia guardada previamente.

---

## ❌ Para qué NO sirve
* **Respaldar archivos sueltos para formatear:** No sirve para salvar únicamente *Documentos, Fotos, Videos o Escritorio* antes de instalar un sistema operativo desde cero (para eso se copian las carpetas manualmente o con herramientas como `robocopy` / `rsync`).
* **Hacer downgrade o cambio limpio de sistema:** Si restaurás una imagen de Clonezilla sobre un sistema nuevo, vas a sobrescribir todo y volver al sistema viejo.
* **Clonar hacia un disco de menor capacidad (por defecto):** El disco o partición de destino debe ser de igual o mayor tamaño que el de origen (aunque los datos ocupen menos espacio, la tabla de particiones exige el mismo tamaño o superior, salvo ajustes manuales avanzados).
* **Almacenar backups en el mismo USB de arranque:** El pendrive donde corre Clonezilla es solo para booteo; la imagen resultante debe guardarse en un **segundo disco externo**, **otra partición/disco interno** o una **carpeta compartida en red (Samba/SSH/NFS)**.

