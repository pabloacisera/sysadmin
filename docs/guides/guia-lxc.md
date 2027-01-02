# LXC desde cero: en Debian y dentro de una VM con QEMU/KVM

## Metadatos
* **Categoría:** `docs/guides/` · Virtualización / Contenedores Linux
* **Relacionados:** [Guía: Proxmox VE dentro de QEMU/KVM](./guia-proxmox-qemu.md), [Guía: Instalación y ejecución de QEMU/KVM](./config-exec-qemu.md), [Guía: Instalación y configuración básica de Nginx](./guia-nginx.md), [Herramienta: QEMU](../../tools/qemu.md), [Herramienta: Nginx](../../tools/nginx.md), [Lección 05 · Servidores](../modulo1/05-servidores.md)

---

## 0. Palabras que necesitas conocer

| Palabra | Qué significa |
|---|---|
| **Host** | Tu computadora real. Aquí, tu Debian. |
| **VM (máquina virtual)** | Una computadora simulada dentro del host. Tiene su propio kernel. |
| **Invitado (guest)** | El sistema operativo que corre dentro de la VM. |
| **Kernel** | El núcleo del sistema operativo. Controla CPU, memoria, discos y red. |
| **Contenedor** | Un espacio aislado que usa el kernel de la máquina donde está (comparte el kernel; no es una VM). |
| **Contenedor de sistema (LXC)** | Contenedor que se parece a una "mini máquina Linux": tiene su propio espacio de usuarios/procesos/red y puede correr varios servicios. |
| **Servicio** | Un programa que queda funcionando y atiende pedidos (nginx, SSH, Samba). |
| **Puerto** | Un número que indica a qué servicio va una conexión (80 = web, 22 = SSH). |

## 1. Qué es LXC

LXC (*Linux Containers*) es una herramienta para crear **contenedores de sistema**: espacios aislados que se comportan como un Linux pequeño e independiente.

Cada contenedor tiene sus propios archivos, usuarios, procesos, red e IP. **No tiene kernel propio** (comparte el [kernel](../glosario.md) de la máquina donde corre).

Imagina un edificio: el kernel es la estructura y las cañerías que todos comparten, y cada contenedor es un departamento con su propia llave y sus propios muebles. Una VM, en cambio, es otra casa completa.

## 2. Cómo funciona

LXC usa funciones que ya trae el kernel de Linux:

- **Namespaces:** limitan lo que el contenedor puede **ver** (sus procesos, su red, sus carpetas).
- **Cgroups:** limitan lo que puede **consumir** (RAM, CPU).
- **Medidas de seguridad** (AppArmor, seccomp): limitan lo que puede **hacer**.

> Ver definiciones: [contenedor de sistema](../glosario.md), [namespace](../glosario.md), [cgroup](../glosario.md).

```text
Máquina con Linux (un solo kernel)
├── Contenedor "web"      → nginx
├── Contenedor "archivos" → Samba
└── Contenedor "pruebas"  → lo que quieras romper
```

## 3. Para qué sirve

- Separar servicios: si rompes `pruebas`, `web` sigue funcionando.
- Probar cosas y borrar el contenedor al terminar.
- Gastar menos RAM y disco que con varias VMs.
- Tener distintas distribuciones Linux sobre la misma máquina.

No sirve para ejecutar Windows ni para usar un kernel distinto.

## 4. LXC y Docker

| | LXC | Docker |
|---|---|---|
| Idea | Una "mini máquina Linux" | Una aplicación empaquetada |
| Qué corre dentro | Varios servicios, con su sistema de arranque | Normalmente un proceso principal |
| Cómo instalas nginx | Entras y usas `apt install nginx` | Ejecutas una imagen que ya lo trae |
| Uso típico | Como un servidor pequeño | Desarrollar y desplegar aplicaciones |

Para un proyecto en Django, Spring Boot o Node, Docker suele usarse para empaquetar la aplicación. LXC es cómodo cuando quieres administrar un "servidor" aislado.

> Ojo: el comando `lxc` (por ejemplo `lxc launch`) pertenece a **LXD**, otra herramienta. En esta guía los comandos son `lxc-create`, `lxc-start`, etc.

## 5. Crear la VM con Ubuntu Server (en el host Debian)

Comprueba que KVM esté disponible:

```bash
ls -l /dev/kvm
```

Si el archivo no existe, activa la virtualización (VT-x o AMD-V) en la BIOS.

Instala QEMU y dale permiso a tu usuario (después cierra sesión y vuelve a entrar):

```bash
sudo apt update
sudo apt install qemu-system-x86 qemu-system-gui qemu-utils
sudo usermod -aG kvm $USER
```

Descarga la ISO de Ubuntu Server desde la web oficial de Ubuntu. Crea un disco vacío:

```bash
mkdir -p /home/pablo-srv/Labs/disks
cd /home/pablo-srv/Labs/disks
qemu-img create -f qcow2 ubuntu-server.qcow2 20G
```

Instala el sistema (cambia la ruta de la ISO por la tuya):

```bash
qemu-system-x86_64 -enable-kvm -cpu host -m 2048 -smp 2 \
  -drive file=ubuntu-server.qcow2,format=qcow2 \
  -cdrom /ruta/a/ubuntu-server.iso -boot d \
  -nic user,model=virtio-net-pci
```

Durante la instalación, marca **Install OpenSSH server**. Al terminar, apaga la VM.

> Si tu host no tiene escritorio gráfico, agrega `-display vnc=127.0.0.1:0` y conéctate con un cliente VNC (desde otra PC, usando un túnel SSH).

### Arrancar la VM ya instalada

```bash
qemu-system-x86_64 -enable-kvm -cpu host -m 2048 -smp 2 \
  -drive file=/home/pablo-srv/Labs/disks/ubuntu-server.qcow2,format=qcow2 \
  -nic user,model=virtio-net-pci,hostfwd=tcp:127.0.0.1:2222-:22,hostfwd=tcp:127.0.0.1:8080-:80
```

| Puerto en el **host** | Lleva al puerto de la **VM** | Para qué |
|---|---|---|
| 2222 | 22 | Entrar por SSH |
| 8080 | 80 | Ver la página web |

Como se usa `127.0.0.1`, solo se puede acceder desde el propio host.

> `-enable-kvm` y `-accel kvm` activan lo mismo, sin diferencia de rendimiento. `-accel` es la forma más nueva y permite indicar una alternativa: `-accel kvm -accel tcg` (`tcg` es emulación por software, mucho más lenta).

Desde otra terminal del host (cambia `usuario`):

```bash
ssh -p 2222 usuario@localhost
```

## 6. Instalar LXC

Hazlo **en la máquina donde quieras los contenedores**: el host o la VM. Dentro de la VM no necesitas KVM ni virtualización anidada.

### 6.1 En Ubuntu Server (la VM invitada)

```bash
sudo apt update
sudo apt install lxc
```

En Ubuntu Server la red de contenedores (`lxcbr0`, un [bridge de red](../glosario.md) interno para LXC) normalmente queda configurada. Compruébalo:

```bash
ip -br a
```

Debe aparecer `lxcbr0` con la IP `10.0.3.1`.

### 6.2 En Debian (el host)

```bash
sudo apt update
sudo apt install lxc lxc-templates dnsmasq-base
echo 'USE_LXC_BRIDGE="true"' | sudo tee /etc/default/lxc-net
sudo nano /etc/lxc/default.conf
```

En ese archivo, reemplaza la línea `lxc.net.0.type = empty` por estas tres, y deja el resto igual:

```text
lxc.net.0.type = veth
lxc.net.0.link = lxcbr0
lxc.net.0.flags = up
```

Activa la red:

```bash
sudo systemctl enable lxc-net
sudo systemctl restart lxc-net
```

## 7. Usar un contenedor (igual en host o VM)

Crear uno llamado `web`, con Debian 13:

```bash
sudo lxc-create -n web -t download -- -d debian -r trixie -a amd64
```

- `-n web`: nombre (lo eliges tú).
- `-t download`: descarga una imagen lista.
- `-d`, `-r`, `-a`: distribución, versión y arquitectura.

Arrancar, ver y entrar:

```bash
sudo lxc-start -n web
sudo lxc-ls -f
sudo lxc-attach -n web --clear-env
```

Ahora estás **dentro del contenedor**:

```bash
apt update
apt install -y nginx curl
curl http://localhost
exit
```

Si ves HTML, nginx funciona. `exit` te devuelve a la máquina anterior.

| Quiero... | Comando |
|---|---|
| Listar contenedores e IPs | `sudo lxc-ls -f` |
| Ver detalles | `sudo lxc-info -n web` |
| Apagar | `sudo lxc-stop -n web` |
| Borrar (apagado, **no se recupera**) | `sudo lxc-destroy -n web` |

Para que arranque solo al encender la máquina, agrega esta línea a `/var/lib/lxc/web/config`:

```text
lxc.start.auto = 1
```

## 8. Ver nginx desde fuera

> Esta sección usa [Nginx](../../tools/nginx.md) como servicio de ejemplo. Para instalarlo y entender su configuración base, ver [Guía: Instalación y configuración básica de Nginx](./guia-nginx.md).

### Caso A: LXC en el host Debian

Mira la IP con `sudo lxc-ls -f` y, desde el host:

```bash
curl http://10.0.3.X
```

### Caso B: nginx instalado directamente en la VM (sin LXC)

**Dentro de la VM**, instala y verifica Nginx (detalle en la [guía de Nginx](./guia-nginx.md#3-instalación)):

```bash
sudo apt update
sudo apt install -y nginx
curl http://localhost
```

Como la VM se arrancó con `hostfwd=tcp:127.0.0.1:8080-:80` (sección 5), QEMU reenvía el puerto 8080 del host al 80 de la VM. Desde el **host**:

```bash
curl http://localhost:8080
```

### Caso C: nginx en un LXC dentro de la VM

Hay dos saltos:

```text
Host localhost:8080  →  VM puerto 80  →  contenedor 10.0.3.100:80
     (hostfwd de QEMU)        (regla en la VM)
```

El primer salto ya lo hace `hostfwd`. Falta el segundo. **Todo lo siguiente se ejecuta en la VM.**

**a) Fijar la IP del contenedor**, para que no cambie:

```bash
sudo lxc-stop -n web
echo 'dhcp-host=web,10.0.3.100' | sudo tee /etc/lxc/dnsmasq.conf
echo 'LXC_DHCP_CONFILE=/etc/lxc/dnsmasq.conf' | sudo tee -a /etc/default/lxc-net
sudo systemctl restart lxc-net
sudo lxc-start -n web
sudo lxc-ls -f
```

Si tienes otros contenedores encendidos, apágalos antes o reinicia la VM.

**b) Averiguar el nombre de la tarjeta de red de la VM:**

```bash
ip route show default
```

El nombre aparece después de `dev` (por ejemplo `enp0s3` o `ens3`).

**c) Redirigir el puerto 80** (cambia `enp0s3` por el tuyo):

```bash
sudo iptables -t nat -A PREROUTING -i enp0s3 -p tcp --dport 80 -j DNAT --to-destination 10.0.3.100:80
```

**d) Probar desde el host:**

```bash
curl http://localhost:8080
```

**e) Hacerlo permanente.** La regla se pierde al reiniciar. Crea un servicio:

```bash
sudo nano /etc/systemd/system/reenvio-web.service
```

```ini
[Unit]
Description=Reenvio del puerto 80 al contenedor web
After=lxc-net.service

[Service]
Type=oneshot
ExecStart=/usr/sbin/iptables -t nat -A PREROUTING -i enp0s3 -p tcp --dport 80 -j DNAT --to-destination 10.0.3.100:80
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable reenvio-web
```

## 9. Si algo falla

Revisa de adentro hacia afuera:

1. **En el contenedor:** `curl http://localhost`
2. **En la VM:** `curl http://10.0.3.100`
3. **En el host:** `curl http://localhost:8080`

El primer paso que falle te dice dónde está el problema.

| Síntoma | Qué revisar |
|---|---|
| El contenedor no tiene IP | `sudo systemctl status lxc-net` y `default.conf` |
| No arranca | `sudo lxc-start -n web -F` muestra los mensajes |
| QEMU dice que el puerto está en uso | Cambia 8080 o 2222 por otro |
| Falla solo el paso 3 | Nombre de la tarjeta y regla `iptables` |

## 10. Buenas prácticas

- Los contenedores creados con `sudo` son **privilegiados**: su root es root en la máquina que los contiene. Úsalos para aprender; para software no confiable, investiga los contenedores *sin privilegios* o usa una VM.
- Anota siempre **en qué máquina** estás. El texto antes del cursor (`usuario@maquina`) te lo indica.
- Practica en la VM. Si algo se rompe, tu host queda a salvo.

## 11. NAT y PAT

- **[NAT](../glosario.md)** (traducción de direcciones de red) cambia la dirección IP de una conexión.
- **PAT** (traducción de puertos) cambia además el puerto, para que muchos equipos compartan **una sola IP** (también llamado *masquerade* en iptables/nftables).

| Quién | Qué usa para salir |
|---|---|
| KVM | Nada: KVM no se encarga de la red |
| QEMU en modo `user` | Un equivalente a NAT con PAT, hecho por el propio programa QEMU |
| LXC con `lxcbr0` | NAT con PAT (*masquerade*), hecho por el kernel de la máquina que tiene los contenedores |

### Salida a internet desde un LXC dentro de la VM

```text
LXC 10.0.3.100
   │  1) traduce LXC (en la VM)
   ▼
VM 10.0.2.15
   │  2) traduce QEMU (en el host)
   ▼
IP del host en tu red
   │  3) traduce tu router
   ▼
IP pública → internet
```

Las respuestas recorren el mismo camino al revés.

### Entrada: reenvío de puertos

Para que alguien **inicie** una conexión hacia adentro hace falta una regla: `hostfwd` en QEMU y `DNAT` en la VM (sección 8).

## 12. Proxmox dentro de QEMU: virtualización anidada

**Proxmox VE** es un sistema basado en Debian, con su propio kernel, que administra VMs (QEMU + KVM) y contenedores (LXC) desde una página web.

Normalmente se instala **directamente sobre el hardware**. Para practicar sin borrar nuestro Debian, lo instalamos dentro de una VM.

### ¿KVM dentro de KVM?

Sí. Se llama **virtualización anidada**: una VM que a su vez puede crear VMs.

```text
PC física (AMD-V o Intel VT-x)
└── Debian + KVM                    nivel 0: el host
    └── QEMU → VM con Proxmox       nivel 1
          ├── LXC                   usa el kernel de Proxmox
          └── QEMU + KVM → VM       nivel 2: anidada
```

- Proxmox tiene su propio kernel y, por lo tanto, su propio KVM.
- Los contenedores LXC **no** son virtualización anidada: solo comparten el kernel de Proxmox. Por eso consumen mucho menos que una VM.

### Requisito para crear VMs dentro de Proxmox

En el host, la virtualización anidada debe estar activada:

```bash
cat /sys/module/kvm_amd/parameters/nested     # procesadores AMD
cat /sys/module/kvm_intel/parameters/nested   # procesadores Intel
```

Debe mostrar `1` o `Y`. Además, la VM de Proxmox se arranca con `-cpu host`, para que vea las funciones de virtualización del procesador.

### En un equipo modesto

Con 4 GB de RAM en total, conviene practicar con contenedores LXC pequeños (256 a 512 MB). Una VM anidada funcionará lenta.