# Guía: Instalación y ejecución de sistemas operativos con QEMU/KVM

## Metadatos
* **Categoría:** `docs/guides/` · Virtualización / Laboratorio
* **Relacionados:** [Herramienta: QEMU](../../tools/qemu.md), [Guía: LXC](./guia-lxc.md), [Proxmox VE dentro de QEMU/KVM](./guia-proxmox-qemu.md), [Implementar macvtap en QEMU/KVM](./implementar-macvtap-qemu.md), [Guía: Tailscale](./guia-tailscale.md)

---

## Prerrequisitos (KVM)

```bash
# Verificar si kvm esta disponible en tu equipo
ls -l /dev/kvm

# Verifica si ya esta en el grupo de usuario
id -nG

# Si no esta
sudo usermod -aG kvm $USER

sudo apt update && sudo apt install qemu-system-x86 qemu-utils qemu-kvm -y
```
Ejecutar boot desde imagen:

1. LiberNT(simulador de windows)

```bash
# 1. Crear el disco virtual dinámico (pesará menos de 200 KB inicialmente)
qemu-img create -f qcow2 /home/pablo-srv/Labs/libernt.qcow2 6G

# 2. Arrancar el instalador de LiberNT desde tu carpeta resources
qemu-system-x86_64 \
  -accel kvm \
  -cpu host \
  -m 2G \
  -smp 2 \
  -cdrom /home/pablo-srv/Desktop/sysadmin/resources/LiberNT-clang-amd64-release-b2dcf61fee5.iso \
  -drive file=/home/pablo-srv/Labs/libernt.qcow2,format=qcow2 \
  -boot d
```

```bash
# Una vez instalado en el disco ya no necesitamos la iso
qemu-system-x86_64 \
  -accel kvm \
  -cpu host \
  -m 2G \
  -smp 2 \
  -drive file=/home/pablo-srv/Labs/libernt.qcow2,format=qcow2 \
  -boot c
```

2. Ubuntu Server

```bash
# 1. Crear el disco virtual dinámico (pesará menos de 200 KB inicialmente)
qemu-img create -f qcow2 /home/pablo-srv/Labs/ubuntu-server.qcow2 10G

# 2. Arrancar el instalador desde la ISO
qemu-system-x86_64 \
  -accel kvm \
  -cpu host \
  -m 2G \
  -smp 2 \
  -cdrom /home/pablo-srv/Labs/ubuntu-22.04.5-live-server-amd64.iso \
  -drive file=/home/pablo-srv/Labs/ubuntu-server.qcow2,format=qcow2 \
  -boot d
```

```bash
# Una vez instalado en el disco ya no necesitamos la iso (modo NAT aislado)
qemu-system-x86_64 \
  -accel kvm \
  -cpu host \
  -m 2G \
  -smp 2 \
  -drive file=/home/pablo-srv/Labs/ubuntu-server.qcow2,format=qcow2 \
  -boot c
```

### Configuración de red física (Modo Bridge)

Para que la VM deje de usar la red interna aislada (10.x.x.x) y actúe como un dispositivo más dentro de la red local con su propia IP asignada por el router, se vincula la interfaz física del host a un puente (br0).

- Iniciar con nic

```bash

qemu-system-x86_64 \
  -accel kvm \
  -cpu host \
  -m 2G \
  -smp 2 \
  -drive file=/home/pablo-srv/Labs/ubuntu-server.qcow,format=qcow2 \
  -nic user,model=virtio-net-pci,hostfwd=tcp::2222-:22 \
  -boot c

```

> Nota: en modo `user` (NAT de QEMU) el guest no comparte literalmente la IP del host; queda detrás de NAT. El *port forwarding* (`hostfwd`) expone un puerto del host hacia el guest, por eso la conexión será `ssh -p 2222 user@<ip-del-host>`. Para acceso directo sin preocuparse por IP/puertos, usar [Tailscale](./guia-tailscale.md).
