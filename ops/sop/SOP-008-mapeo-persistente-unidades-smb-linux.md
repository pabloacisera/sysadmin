# SOP-008: Mapeo persistente de unidades SMB en Linux (Samba sobre Tailscale)

## Metadatos
* **ID / Caso:** `SOP-008` · `samba-smb-linux` (Procedimiento estándar)
* **Alcance:** Estaciones cliente Linux (desktop, Thunar/GVFS) que consumen recursos compartidos Samba por IP/DNS de Tailscale
* **Anterior:** N/A
* **Siguiente:** N/A
* **Relacionados:** [Guía: Instalación y configuración de Samba](../../docs/guides/instalacion-samba.md), [Guía: Tailscale](../../docs/guides/guia-tailscale.md), [Herramienta: Samba](../../tools/samba.md), [SOP-006: Mapeo persistente de unidades SMB en Windows](./SOP-006-mapeo-persistente-unidades-smb-windows.md)

---

## Propósito y alcance
* Estandarizar el montaje de un recurso compartido SMB (Samba) en un cliente Linux para que quede disponible como unidad de red en el explorador de archivos (Thunar, compatible con GVFS) y se monte de forma persistente tras reinicio.
* Aplica a escritorios Linux (ej. Debian/XFCE con Thunar). En equipos sin entorno gráfico, omitir la opción de visibilidad en el explorador (`x-gvfs-show`).

## Prerrequisitos
* Servidor Samba operativo y accesible (servicio `smbd` activo; ver [guía de instalación](../../docs/guides/instalacion-samba.md)).
* Recurso compartido creado en el servidor (ej. `[Shared]` con ruta `/srv/shared`) y usuario Samba dado de alta (`smbpasswd -a <usuario>`).
* Conectividad de red al servidor (LAN o Tailscale). Si se usa Tailscale, el nodo debe estar autenticado y resolviendo IP/MagicDNS (ver [guía de Tailscale](../../docs/guides/guia-tailscale.md)).
* Usuario con privilegios `sudo` en la estación cliente.
* Paquete cliente CIFS disponible.

> **Nota:** CIFS/SMB es el protocolo de compartición de archivos en red que usa Samba. Un "punto de montaje" es la carpeta local donde aparecerá el contenido remoto. `fstab` es el archivo de configuración de Linux que define montajes de discos/recursos. Ver [glosario](../../docs/glosario.md).

## Procedimiento estándar

### 1. Instalar el cliente CIFS
```bash
sudo apt update
sudo apt install cifs-utils -y
```

### 2. Crear el punto de montaje
Usar un directorio bajo `/media` para que el explorador (Thunar/GVFS) lo muestre como unidad de red.

```bash
sudo mkdir -p /media/samba-shared
```

### 3. Guardar credenciales de Samba (no en texto plano en fstab)
Crear un archivo de credenciales legible solo por root:

```bash
sudo tee /root/.smbcredentials-shared > /dev/null << 'EOF'
username=<usuario_samba>
password=<contraseña_samba>
EOF
sudo chmod 600 /root/.smbcredentials-shared
```

> Reemplazar `<usuario_samba>` y `<contraseña_samba>` por los valores reales. No commitear ni compartir este archivo.

> Si aun no lo hiciste ejecuta `sudo smbpasswd -a <user>` para establecer la credencial que deberas colocar en el archivo e configuración.

### 4. Prueba de montaje manual (validación previa)
Montar una vez de forma manual para confirmar conectividad y credenciales antes de hacerlo persistente:

```bash
sudo mount -t cifs //<servidor>/<recurso> /media/samba-shared \
  -o credentials=/root/.smbcredentials-shared,uid=1000,gid=1000,x-gvfs-show
```

* `//<servidor>/<recurso>`: host/IP (o MagicDNS de Tailscale) y nombre del recurso compartido publicado por Samba.
* `uid=1000,gid=1000`: asigna la propiedad visible al usuario local (ajustar con `id -u` / `id -g` si no es 1000).
* `x-gvfs-show`: solicita mostrar el volumen en el explorador de archivos compatible con GVFS (Thunar).

Verificar acceso:
```bash
ls -la /media/samba-shared
```

Desmontar la prueba (la persistencia se configura en el paso siguiente):
```bash
sudo umount /media/samba-shared
```

### 5. Configurar montaje persistente (fstab + automount)
Respaldar `fstab` y agregar la entrada de montaje. Usar `x-systemd.automount` para que el montaje se realice al primer acceso (evita fallos si la red/Tailscale no está lista al arranque).

```bash
sudo cp /etc/fstab /etc/fstab.bak
```

Agregar esta línea al final de `/etc/fstab` (reemplazar `<servidor>` y `<recurso>`):

```fstab
//<servidor>/<recurso>  /media/samba-shared  cifs  credentials=/root/.smbcredentials-shared,uid=1000,gid=1000,file_mode=0640,dir_mode=0750,_netdev,nofail,x-systemd.automount,x-gvfs-show  0  0
```

Ejemplo con MagicDNS de Tailscale:
```fstab
//debian-pc.tailnet.ts.net/Shared  /media/samba-shared  cifs  credentials=/root/.smbcredentials-shared,uid=1000,gid=1000,file_mode=0640,dir_mode=0750,_netdev,nofail,x-systemd.automount,x-gvfs-show  0  0
```

> **Opciones clave:**
> - `_netdev`: indica que el montaje depende de la red.
> - `nofail`: no bloquea el arranque si el recurso no está disponible.
> - `x-systemd.automount`: monta al acceder (automount), útil con Tailscale.
> - `x-gvfs-show`: muestra la unidad en Thunar/explorador.

Aplicar y validar la configuración:
```bash
sudo systemctl daemon-reload
sudo mount -a
```

### 6. Verificar montaje y visibilidad en Thunar
```bash
findmnt -t cifs
ls -la /media/samba-shared
```

Comprobar también desde Thunar que aparece la unidad en el panel lateral y permite navegar/leer/escribir según permisos.

## Criterios de cierre / Auditoría
* Existe la entrada en `/etc/fstab` apuntando al recurso SMB correcto y al archivo de credenciales.
* `/root/.smbcredentials-shared` existe con permisos `600`.
* `findmnt -t cifs` (o el acceso al punto de montaje) muestra el recurso montado.
* La unidad es visible en Thunar y permite operaciones según los permisos otorgados en Samba.
* Tras reiniciar el cliente Linux, la unidad vuelve a estar disponible (al arranque o al primer acceso, por automount).

## Reversión (Rollback)
1. Desmontar la unidad (si está montada):
   ```bash
   sudo umount /media/samba-shared
   ```
2. Quitar (o comentar) la línea agregada en `/etc/fstab` (o restaurar el respaldo):
   ```bash
   sudo cp /etc/fstab.bak /etc/fstab
   sudo systemctl daemon-reload
   ```
3. Eliminar credenciales y punto de montaje (si ya no se usan):
   ```bash
   sudo shred -u /root/.smbcredentials-shared
   sudo rmdir /media/samba-shared
   ```

## Notas operativas
* Si la red virtual es Tailscale, se puede usar la IP `100.x.y.z` o el nombre MagicDNS del servidor. Mantener la misma identidad que resuelve el nodo.
* Para montaje temporal (una sola sesión, sin persistencia), usar solo el paso 4 y desmontar con `umount` al finalizar.
* Si el usuario local no es UID/GID 1000, ajustar `uid`/`gid` (`id` muestra los valores reales).
* Para que el recurso `/srv/shared` exista en el servidor, ver la sección de creación de share en la [guía de instalación de Samba](../../docs/guides/instalacion-samba.md).
