# Proxmox VE dentro de QEMU/KVM

## Metadatos
* **Categoría:** `docs/guides/` · Virtualización / Plataforma
* **Relacionados:** [Guía: LXC (contenedores Linux)](./guia-lxc.md), [Guía: Instalación y ejecución de QEMU/KVM](./config-exec-qemu.md), [Herramienta: QEMU](../../tools/qemu.md), [Lección 05 · Servidores](../modulo1/05-servidores.md)

---

## 1. Qué es Proxmox VE

Es un sistema operativo basado en Debian para **crear y administrar máquinas virtuales y contenedores** desde una página web (un [hipervisor](../glosario.md) tipo 1 orientado a gestión).

- **QEMU + KVM:** máquinas virtuales, cada una con su propio kernel.
- **LXC:** contenedores, que comparten el kernel de Proxmox (ver [Guía: LXC](./guia-lxc.md)).

## 2. Para qué sirve

- Tener varios "servidores" en un solo equipo (web, archivos, base de datos).
- Crear, apagar, copiar y respaldar VMs y contenedores desde el navegador o la terminal.
- Practicar administración de servidores.

Normalmente se instala directo sobre el hardware. Aquí va **dentro de una VM** ([virtualización anidada](../glosario.md): ejecutar un hipervisor dentro de otra VM), para no borrar el Debian del host.

## 3. Levantarlo con QEMU

Equipo de referencia: Sempron 2650 y 4 GB de RAM. Funciona, pero conviene usar contenedores LXC pequeños.

### 3.1 Comprobar KVM (en el host)

```bash
ls /dev/kvm
cat /sys/module/kvm_amd/parameters/nested   # debe mostrar 1 o Y
```

En Intel, usa `kvm_intel` en lugar de `kvm_amd`. Si `nested` no está en `1/Y`, la virtualización anidada no está habilitada y las VMs dentro de Proxmox irán muy lentas o fallarán.

### 3.2 Crear el disco

Descarga la ISO de Proxmox VE desde su web oficial.

```bash
cd /home/pablo-srv/Labs/disks
qemu-img create -f qcow2 proxmox.qcow2 32G
```

### 3.3 Instalar

Cambia la ruta de la ISO por la tuya:

```bash
qemu-system-x86_64 -enable-kvm -cpu host -m 2560 -smp 2 \
  -drive file=proxmox.qcow2,format=qcow2 \
  -cdrom /ruta/a/proxmox-ve.iso -boot d \
  -nic user,model=virtio-net-pci
```

Elige **Terminal UI**, sistema de archivos `ext4`, y en la red:

| Campo | Valor |
|---|---|
| Management Interface | la que aparezca |
| Hostname (FQDN) | `pve.home.arpa` |
| IP Address (CIDR) | `10.0.2.15/24` |
| Gateway | `10.0.2.2` |
| DNS Server | `10.0.2.3` |

Al terminar, apaga la VM.

### 3.4 Arrancar desde el disco

Guarda esto como `proxmox.sh`:

```bash
#!/bin/sh
qemu-system-x86_64 -enable-kvm -cpu host -m 2560 -smp 2 \
  -drive file=/home/pablo-srv/Labs/disks/proxmox.qcow2,format=qcow2 \
  -nic user,model=virtio-net-pci,hostfwd=tcp:127.0.0.1:8006-:8006,hostfwd=tcp:127.0.0.1:2222-:22
```

Ejecútalo con `sh proxmox.sh`. En `Welcome to GRUB!` puede tardar un poco.

### 3.5 Entrar

- **Web:** `https://localhost:8006`, usuario `root`, dominio Linux PAM.
- **Terminal:** `ssh -p 2222 root@localhost`

### 3.6 Repositorios (para poder actualizar)

Sin suscripción, ve a **pve → Actualizaciones → Repositorios**: desactiva los repositorios *enterprise* y agrega **No-Subscription**. Este repositorio sirve para pruebas y laboratorios.

## 4. Certificados

El navegador muestra **No es seguro** porque no confía en la autoridad propia de Proxmox que firmó su certificado. La conexión ya va cifrada.

Crearemos un certificado con `mkcert`, una autoridad local en la que tu host sí confiará.

### 4.1 Crear el certificado (en el host, sin `sudo` para mkcert)

```bash
sudo apt install mkcert libnss3-tools
mkdir -p ~/Labs/certs && cd ~/Labs/certs
mkcert -install
mkcert localhost 127.0.0.1
```

Se crean `localhost+1.pem` (certificado) y `localhost+1-key.pem` (clave privada).

### 4.2 Copiarlo a Proxmox

Con la VM encendida (en `scp`, el puerto va con `-P` mayúscula):

```bash
scp -P 2222 localhost+1.pem localhost+1-key.pem root@localhost:/root/
```

### 4.3 Instalarlo (dentro de Proxmox)

```bash
ssh -p 2222 root@localhost
pvenode cert set /root/localhost+1.pem /root/localhost+1-key.pem --force --restart
```

Cierra el navegador por completo, ábrelo de nuevo y entra a `https://localhost:8006`.

### 4.4 Volver atrás

Si algo falla, dentro de Proxmox:

```bash
pvenode cert delete --restart
```

### 4.5 Cuidados

- El certificado sirve para `localhost` y `127.0.0.1`, no para otras direcciones.
- Solo confiará en él el equipo donde ejecutaste `mkcert -install`.
- **Nunca compartas** `rootCA-key.pem` (puedes ver su carpeta con `mkcert -CAROOT`).