# Guía: Instalación y configuración de Samba (servidor de archivos)

## Metadatos
* **Categoría:** `docs/guides/` · Redes / Compartición de archivos
* **Relacionados:** [Herramienta: Samba](../../tools/samba.md)

---

## Instalación de Samba

```bash
sudo apt update && sudo apt install samba -y
```

El servicio (demonio) principal que gestiona los archivos compartidos se llama `smbd`.

### Estructura a simular

```mermaid
graph TD
    Admin["Mario (Admin)<br/>Acceso Total (ACL: rwx)"]
    Root["/srv/datos<br/>Recurso: \\\\IP\\Datos_Admin"]
    
    Admin -->|Mapea unidad Z:| Root
    
    Root --> Fin["/financieros<br/>Recurso: \\\\IP\\Financieros"]
    Root --> Cont["/contable<br/>Recurso: \\\\IP\\Contable"]
    Root --> Leg["/contratos_legislacion<br/>Recurso: \\\\IP\\Contratos y Legislacion"]
    
    Fin --- GFin["Grupo: financiero (2770)"]
    GFin --> U1["maria"]
    GFin --> U2["santiago"]
    
    Cont --- GCont["Grupo: contable (2770)"]
    GCont --> U3["esteban"]
    GCont --> U4["mariano"]
    GCont --> U5["pablo"]
    
    Leg --- GLeg["Grupo: legal (2770)"]
    GLeg --> U6["jose"]
    GLeg --> U7["pedro"]
```

Para gestionar manualmente la estructura, la mejor práctica es administrar los accesos mediante grupos de Linux y permisos granulares (ACL), configurando los recursos compartidos para acceso exclusivo por área.

### 1. Crear los grupos por área
Creamos un grupo por cada departamento y uno para administración.

```bash
sudo groupadd legal
sudo groupadd financiero
sudo groupadd contable
sudo groupadd admin_datos
```

### 2. Crear los usuarios y asignarlos a sus grupos
Estos usuarios son usuarios de sistema sin acceso interactivo (no pueden iniciar sesión en la terminal ni tienen carpeta personal), creados exclusivamente para conectarse por red a través de Samba.

```bash
# -M: no crea carpeta personal (/home/usuario)
# -s /sbin/nologin: bloquea el acceso a la terminal del servidor
# -G: designa a qué grupo pertenece

sudo useradd -M -s /sbin/nologin -G legal jose
sudo useradd -M -s /sbin/nologin -G legal pedro

sudo useradd -M -s /sbin/nologin -G financiero maria
sudo useradd -M -s /sbin/nologin -G financiero santiago

sudo useradd -M -s /sbin/nologin -G contable esteban
sudo useradd -M -s /sbin/nologin -G contable mariano
sudo useradd -M -s /sbin/nologin -G contable pablo

sudo useradd -M -s /sbin/nologin -G admin_datos mario
```

### 3. Dar de alta en Samba a cada usuario creado
Samba tiene su propia base de datos interna para contraseñas. Ejecutá estos comandos para asignar la clave de red a cada uno:

```bash
sudo smbpasswd -a jose
sudo smbpasswd -a pedro
sudo smbpasswd -a maria
sudo smbpasswd -a santiago
sudo smbpasswd -a esteban
sudo smbpasswd -a mariano
sudo smbpasswd -a pablo
sudo smbpasswd -a mario
```

### 4. Crear la estructura de carpetas
Creamos el directorio raíz `/srv/datos` y las subcarpetas correspondientes a cada área (coincidiendo con el diagrama):

```bash
sudo mkdir -p /srv/datos/financieros /srv/datos/contable /srv/datos/contratos_legislacion
```

### 5. Definir acceso y permisos de las carpetas
Definimos a quién pertenece cada directorio y qué acciones están permitidas (leer, escribir, entrar):

- `chown`: cambia el usuario y grupo propietario (`usuario:grupo`).
- `root`: administrador del sistema.
- `-R`: recursivo (aplica a la carpeta raíz y todo su contenido).
- `chmod`: modifica los permisos de lectura, escritura y ejecución.
- `755` / `2770`: permisos numéricos. El `2` inicial (bit SGID) obliga a que todo archivo nuevo herede el grupo de la carpeta y no el del usuario que lo creó.

```bash
sudo chown -R root:admin_datos /srv/datos
sudo chmod 755 /srv/datos

sudo chown -R root:financiero /srv/datos/financieros
sudo chmod 2770 /srv/datos/financieros

sudo chown -R root:contable /srv/datos/contable
sudo chmod 2770 /srv/datos/contable

sudo chown -R root:legal /srv/datos/contratos_legislacion
sudo chmod 2770 /srv/datos/contratos_legislacion
```

### 6. Dar acceso total al administrador mediante ACL (Access Control List)
Como Linux solo permite asignar un grupo propietario por carpeta, usamos ACL para que Mario tenga control total (`rwx`) sobre toda la estructura y sobre los archivos futuros (`-d`):

```bash
sudo apt install acl -y
sudo setfacl -R -m u:mario:rwx /srv/datos
sudo setfacl -R -d -m u:mario:rwx /srv/datos
```

### 7. Configurar los recursos compartidos en Samba
Hacemos una copia de respaldo de la configuración original y editamos el archivo principal:

```bash
sudo cp /etc/samba/smb.conf /etc/samba/smb.conf.bak
sudo nano /etc/samba/smb.conf
```

Agregamos las siguientes secciones al final del archivo:

```ini
[Financieros]
   path = /srv/datos/financieros
   valid users = @financiero, mario
   force group = financiero
   read only = no
   create mask = 0660
   directory mask = 2770

[Contable]
   path = /srv/datos/contable
   valid users = @contable, mario
   force group = contable
   read only = no
   create mask = 0660
   directory mask = 2770

[Contratos y Legislacion]
   path = /srv/datos/contratos_legislacion
   valid users = @legal, mario
   force group = legal
   read only = no
   create mask = 0660
   directory mask = 2770

[Datos_Admin]
   path = /srv/datos
   valid users = mario
   read only = no
   create mask = 0660
   directory mask = 2770
```

Verificamos la sintaxis de configuración y reiniciamos el servicio para aplicar los cambios:

```bash
testparm
sudo systemctl restart smbd
```
### Testeo desde windows

Windows por seguridad no permite vincular dos dispositivos de red desde el mismo servidor, asi que vamos a modificar el host para poder engañar al sistema

*Un detalle técnico importante en Windows antes de empezar:*
Windows bloquea por defecto abrir dos conexiones simultáneas a un mismo servidor usando dos usuarios distintos (error 1219). Para poder montar el Disco Y como jose y el Disco Z como mario al mismo tiempo en tu notebook de prueba, usá la IP del servidor para uno y el nombre del equipo (hostname) para el otro (o agregá una segunda entrada en tu archivo hosts de Windows).

vamos a abrir con un editor de texto y verificar que la resolución de nombres de tailscale haya sido escrito en el registro. Ejecutar `notepad C:\Windows\System32\drivers\etc\hosts`. Si esta correctamente escrito podemos usar el nombre del server y su ip para cada disco virtual.

```powershell
net use Z: "\\dns-tailscale\<nombre-bloque-grupo>" /user:<name>

net use Y: "\\ip-tailscale\<nombre-bloque-samba>" /user:<name>
```