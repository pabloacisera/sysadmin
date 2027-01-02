# QEMU

**QEMU** (*Quick Emulator*) es un emulador y virtualizador de código abierto que permite ejecutar sistemas operativos completos dentro de otros sistemas. Opera en dos modos:

1. **Modo virtualización (KVM):** si el sistema guest tiene la misma arquitectura que el host, QEMU usa KVM (*Kernel-based Virtual Machine*) para ejecutar instrucciones directamente en la CPU con aceleración por hardware.
2. **Modo emulación (TCG):** cuando la arquitectura es diferente (por ejemplo, ARM sobre x86), QEMU traduce instrucciones en tiempo real mediante TCG (*Tiny Code Generator*).

## ¿Por qué aprenderlo?

- Es la base tecnológica de plataformas como Proxmox, OpenStack y libvirt.
- Permite montar laboratorios rápidos y reproducibles sin hardware dedicado.

## Diferencia con Docker

Docker comparte el kernel del host (contenedores); QEMU/KVM ejecuta un sistema operativo guest completo con su propio kernel (máquina virtual).

**Siguiente lectura:** [Guía de instalación y ejecución de QEMU/KVM](../docs/guides/config-exec-qemu.md)

**Relacionado:** [Guía de LXC](../docs/guides/guia-lxc.md), [Proxmox VE dentro de QEMU/KVM](../docs/guides/guia-proxmox-qemu.md), [Implementar macvtap en QEMU/KVM](../docs/guides/implementar-macvtap-qemu.md)