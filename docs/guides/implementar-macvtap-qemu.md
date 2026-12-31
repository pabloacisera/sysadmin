# Implementar macvtap en QEMU/KVM

## Metadatos
* **Categoría:** `docs/guides/` · Virtualización / Redes en máquinas virtuales KVM
* **Relacionados:** [Guía: Instalación y ejecución de QEMU/KVM](./config-exec-qemu.md), [Herramienta: QEMU](../../tools/qemu.md), [NIC en Hardware de PC](../modulo1/03-hardware-pc.md#adaptador-de-red-nic-ethernet-y-wi-fi), [Lección 04 · Red física](../modulo1/04-redes-fisicas.md)

Cuando levantamos un maquina virtual kvm debemos establecer un formato de interfaz de red virtual, y existen 3 maneras de hacerlo:

1. **Modo `user` (NAT):** la VM navega a través de una traducción de direcciones ([NAT](../glosario.md)) hecha por el host. No tiene IP propia en tu red local (LAN) y es el modo por defecto más simple.
2. **Modo `bridge` (puente Linux):** se crea un switch virtual en software en el host (`br0`) y se le conectan tanto la placa de red física como las VMs. Cada VM tiene IP propia en la LAN.
3. **`macvtap` (interfaz directa):** la VM se conecta a través de una interfaz virtual (`macvtap`) montada directamente sobre la placa de red física, **sin crear bridge y sin tocar la IP del host**.

En esta guía vas a entender las tres opciones para saber cuándo conviene cada una, y aprender a configurar paso a paso **`macvtap`** en QEMU/KVM usando libvirt (`virsh` / `virt-manager`) o QEMU directo por línea de comandos.

> **Términos que quizá sean nuevos:** [macvtap](../glosario.md) es un driver del kernel Linux que da a cada VM su propia dirección MAC sobre una placa física; un [bridge (puente)](../glosario.md) es un switch virtual por software dentro del host; una [interfaz TAP](../glosario.md) es el punto de conexión de capa 2 que usa QEMU para mover tramas entre el guest y el host. Todas las definiciones cortas están en el [glosario](../glosario.md).

---

## Las 3 maneras de conectar red a una VM comparadas

| Característica | 1. Modo `user` (NAT) | 2. Bridge (`br0`) | 3. `macvtap` |
|---|---|---|---|
| ¿Necesita configurar red en el host? | No, funciona recién instalado | Sí: hay que crear `br0` y pasarle la IP del host | No: el host conserva su red tal cual está |
| ¿IP de la VM en tu LAN? | No (usa rango interno como `10.0.2.x` o `192.168.122.x`) | Sí (la reparte el router por DHCP) | Sí (la reparte el router por DHCP) |
| ¿Otra PC de tu LAN entra directo a la VM? | No sin *port forwarding* (`hostfwd` / DNAT) | Sí, directo | Sí, directo |
| ¿El host se comunica fácil con la VM? | Sí (IP interna del guest o puertos reenviados) | Sí, directo | **No por defecto** (tiene solución, ver sección específica) |
| ¿Funciona sobre Wi-Fi del host? | Sí (NAT siempre funciona) | Generalmente **no** en modo cliente común | Generalmente **no** en modo cliente común |
| ¿Dónde la usamos en este repo? | Instalación y laboratorio rápido ([guía QEMU](./config-exec-qemu.md)) | Servidores de laboratorio en LAN ([notas Bridge](./config-exec-qemu.md#configuración-de-red-física-modo-bridge)) | Exponer VMs en la LAN sin reconfigurar el host |

### 1. Modo `user` (NAT de usuarios)

En QEMU puro se llama `-nic user` (usa un motor en software llamado SLIRP, sin necesitar `root` ni crear interfaces en el host). En libvirt suele llamarse red `default` en modo NAT (`virbr0`, típicamente `192.168.122.0/24` con `dnsmasq`).

- Sirve para instalar el SO, descargar paquetes (`apt`) y entrar por SSH reenviando un puerto, como en tu guía base:

  ```bash
  qemu-system-x86_64 \
    -accel kvm -cpu host -m 2G -smp 2 \
    -drive file=ubuntu-vm.qcow2,format=qcow2 \
    -nic user,model=virtio-net-pci,hostfwd=tcp::2222-:22
  # Desde el host: ssh -p 2222 usuario@127.0.0.1
  ```

### 2. Modo `bridge` (puente Linux `br0`)

Se crea un dispositivo `br0` en el host y se *esclaviza* (asocia) la placa física dentro de él. La dirección IP del host pasa a configurarse en `br0`, y las VMs se enchufan a `br0` mediante interfaces TAP.

- Ventaja principal: comunicación total y transparente entre host, VMs y resto de la LAN, sin la restricción de host↔VM de `macvtap`.
- Riesgo principal: reconfigurar la red del host. Si estás conectado por SSH a un servidor y movés la IP mal, **perdés el acceso remoto al host**.
- Tu guía ya menciona la idea en [Configuración de red física (Modo Bridge)](./config-exec-qemu.md#configuración-de-red-física-modo-bridge) (ojo: en esa nota el comando de ejemplo todavía usa `-nic user`; para bridge real en QEMU se usa una interfaz TAP asociada a `br0` con `-netdev tap,ifname=tap0,script=no,downscript=no`).

### 3. `macvtap`

Con `macvtap` no creás ningún `br0` ni movés la IP del host. Cada VM recibe su propia interfaz `macvtap` hija de la NIC física (por ejemplo `enp3s0`), con su **propia dirección MAC**.

```text
Con Bridge (br0):                              Con macvtap:

       LAN (router)                                   LAN (router)
           |                                              |
      enp3s0 (sin IP)                                enp3s0 (IP del host: .100)
           |                                              |
      [ Bridge br0 ]                                 (kernel: macvtap)
      /      |      \                                /       |       \
   tap0    tap1    ...                           macvtap0  macvtap1   ...
  (VM 1)  (VM 2)                                 (VM 1)    (VM 2)

  IP host vive en br0.                           IP host sigue en enp3s0.
  Host habla directo con VM1.                    Host NO habla con VM1 por defecto
                                                 (VM1 sí habla con otras VMs y con la LAN).
```

**¿Por qué `macvtap` y no otro bridge?** Porque `macvtap` separa los caminos de red: el host sigue usando `enp3s0` con su IP normal para su propio tráfico, mientras que cada VM sale al switch/router con una MAC distinta sobre el mismo cable Ethernet.

### Modos de funcionamiento de `macvtap`

El parámetro `mode` (en `ip link` o en `<source ... mode="..."/>` de libvirt) define qué pasa con el tráfico que sale de la VM:

| Modo | Qué hace | Cuándo usarlo |
|---|---|---|
| `bridge` (por defecto) | El tráfico entre interfaces `macvtap` de la **misma** placa física se reenvía por software dentro del kernel, sin salir al cable. | Uso normal y laboratorios con varias VMs (es el recomendado). **No crea un `br0`**, solo es el nombre del modo. |
| `private` | Prohíbe la comunicación directa entre interfaces `macvtap` de la misma placa física; todo sale al switch externo. | Cuando querés aislar las VMs entre sí a nivel capa 2 (que solo se hablen pasando por el router/firewall externo). |
| `vepa` | Todo el tráfico (incluso entre VMs del mismo host) sale hacia el switch físico externo. | Data centers con switches que soportan *hairpin* / *reflective relay* (IEEE 802.1Qbg). Si el switch no lo soporta, las VMs no se ven entre sí. |
| `passthrough` (en `ip link`: `passthru`) | Entrega la placa física en exclusiva a **una sola** VM. | Casos especiales de alto rendimiento. La placa deja de estar disponible para el host mientras tanto (no la uses sobre tu única placa si te conectás al host). |

---

## Prerrequisitos

1. **Una placa de red Ethernet cableada** en el host. En Wi-Fi modo cliente común (`wlan0` / `wlp...`) `macvtap` en modo `bridge` suele fallar o perder paquetes: los puntos de acceso Wi-Fi 802.11 normales solo aceptan tramas con la **una única MAC** con la que se asoció la notebook (salvo configuraciones especiales WDS de 4 direcciones, que `macvtap` no usa).
2. **QEMU/KVM y libvirt** instalados en Debian/Ubuntu (para las opciones con `virsh` o `virt-manager`; si vas a usar solo QEMU por CLI sin libvirt, alcanza con `qemu-system-x86 qemu-kvm`):

   ```bash
   sudo apt update
   sudo apt install -y qemu-system-x86 qemu-kvm libvirt-daemon-system libvirt-clients iproute2
   # Opcional para interfaz gráfica:
   sudo apt install -y virt-manager

   sudo systemctl enable --now libvirtd
   ```

3. **Módulo `macvtap` cargado en el kernel:**

   ```bash
   sudo modprobe macvtap
   lsmod | grep macvtap
   ```

4. **Identificar el nombre exacto de tu placa Ethernet** (no usar `lo` ni interfaces de VPN como `tailscale0`):

   ```bash
   ip -br link
   ip -br addr
   ```

   En los ejemplos vamos a suponer que tu placa cableada se llama **`enp3s0`** y tu LAN es `192.168.1.0/24` (router en `192.168.1.1`). Reemplazá `enp3s0` y las IPs por las de tu red real.

> **Cuidado con *port security* en switches/routers:** algunos switches administrables limitan a 1 la cantidad de direcciones MAC aprendidas por puerto. Como `macvtap` hace que por tu cable aparezcan **dos MAC distintas** (la del host y la de la VM), ese switch podría bloquearte el puerto. En routers domésticos comunes esto no suele estar activado.

---

## Pasos de implementación

### Implementar macvtap

Elegí **una** de las tres opciones según cómo administres tus VMs (no hace falta hacer las tres: todas logran lo mismo).

#### Opción A: Con libvirt (`virsh`), recomendada para VMs administradas

Libvirt crea y destruye las interfaces `macvtap` automáticamente cada vez que arrancás y apagás la VM.

1. Ver el nombre exacto de tu VM en libvirt:

   ```bash
   sudo virsh list --all
   ```

   Supongamos que la VM se llama `mi-vm`.

2. Agregar la interfaz `macvtap` (en libvirt se llama interfaz de tipo **`direct`**):

   **Forma persistente editando el XML de la VM (método más claro y confiable):**

   ```bash
   sudo virsh edit mi-vm
   ```

   Dentro de la sección `<devices> ... </devices>` agregá este bloque (o reemplazá la `<interface>` vieja si querías cambiarle el modo):

   ```xml
   <interface type='direct'>
     <mac address='52:54:00:aa:bb:02'/>
     <source dev='enp3s0' mode='bridge'/>
     <model type='virtio'/>
   </interface>
   ```

   Guardá y salí del editor. Si la VM estaba apagada, arrancala con `sudo virsh start mi-vm`; si estaba encendida y editaste el XML persistente, apagala y volvé a encenderla para que tome el cambio.

   **Forma rápida por comando (sin abrir editor):**

   ```bash
   # En caliente (--live) y para que quede guardada en futuros arranques (--config)
   sudo virsh attach-interface --domain mi-vm \
     --type direct \
     --source enp3s0 \
     --source-mode bridge \
     --model virtio \
     --mac 52:54:00:aa:bb:02 \
     --live --config
   ```

   *(Si la VM está apagada, quitá `--live` para que se aplique al próximo encendido).*

3. Validar desde el host que la interfaz existe (con la VM encendida):

   ```bash
   ip link
   ```

   Vas a ver una interfaz `macvtap...` asociada a tu `enp3s0`.

4. Validar **dentro de la VM** (entrando por consola de `virt-manager` o por la IP anterior si todavía tenía otra placa de red):

   ```bash
   # Ver las interfaces de red de la VM
   ip -br addr

   # Si tiene systemd-networkd / dhclient y no tomó IP sola, pedir DHCP (ajustar nombre ej. ens3 / enp1s0)
   sudo dhclient

   # Ver qué puerta de enlace (gateway) tomó y qué IP tiene
   ip route

   # Probar salida al router y a Internet
   ping -c 3 192.168.1.1
   ping -c 3 1.1.1.1
   ```

   La IP de la VM debe ser de tu red real (`192.168.1.x`, repartida por tu router), **no** `192.168.122.x`.

5. Validar desde **otra computadora de tu LAN** (o desde el celular con la PC): hacé `ping <IP-de-la-VM>`. Tiene que responder directo, sin abrir puertos ni hacer `hostfwd`.

6. Para **quitar** la interfaz `macvtap` de la VM (volver atrás):

   ```bash
   sudo virsh detach-interface --domain mi-vm --type direct --mac 52:54:00:aa:bb:02 --live --config
   ```

   *(Si está apagada, omití `--live`).*

> **Cómo lo hace libvirt por dentro (para entender lo que ves en `ps`):** libvirt crea la interfaz `macvtap` con el kernel, abre el dispositivo especial `/dev/tap<índice>` y le pasa ese descriptor abierto a QEMU con `-netdev tap,fd=N`. Por eso si mirás `ps aux | grep qemu` no vas a ver escrito `macvtap` en el comando: vas a ver `-netdev tap,fd=...`.

#### Opción B: Con `virt-manager` (interfaz gráfica)

1. Abrí `virt-manager`, hacé doble clic sobre tu VM y entrá a **Mostrar detalles de hardware virtual** (ícono de lámpara / llave inglesa).
2. Para agregar una segunda placa (o cambiar la existente): hacé clic en **Agregar hardware (Add Hardware) → Interfaz de red (Network Interface)**.
3. En **Origen de red (Network source)** elegí **`macvtap`** (en algunas versiones aparece como **`Direct macvtap`** o **`Direct`**).
4. En el dispositivo origen elegí tu placa cableada (ej. `enp3s0: ...`), en **Modo (Mode)** dejá **`Bridge (default)`** y en **Modelo de dispositivo** elegí **`virtio`**.
5. Hacé clic en **Finalizar (Finish)** / **Aplicar (Apply)**. Si modificaste el XML en frío, reiniciá la VM.
6. Validá dentro de la VM con `ip -br addr` y `ping` al router como en el paso 4 de la Opción A.

#### Opción C: Con QEMU puro por línea de comandos (sin libvirt)

Acá la interfaz `macvtap` la creás vos a mano con `ip link`. Hay un detalle técnico importante: **no se la pasa a QEMU con `ifname=macvtap-vm0`** como si fuera una TAP común, porque `macvtap` no se abre con `TUNSETIFF` sobre `/dev/net/tun`, sino abriendo su archivo de dispositivo `/dev/tap<índice>`. Por eso le pasamos a QEMU un **descriptor de archivo abierto (`fd=3`)**.

Guardá este bloque y ejecutalo (ajustando `NIC` y `DISCO` a tu equipo):

```bash
#!/usr/bin/env bash
set -euo pipefail

NIC="enp3s0"                          # Tu placa Ethernet cableada
DISCO="ubuntu-vm.qcow2"               # Tu disco qcow2 existente
MAC_VM="52:54:00:aa:bb:03"            # MAC que tendrá la VM

# 1. Crear y levantar la interfaz macvtap en modo bridge (no toca la IP del host)
sudo ip link add link "$NIC" name macvtap-vm0 type macvtap mode bridge
sudo ip link set dev macvtap-vm0 up

# 2. Averiguar su índice: macvtap crea /dev/tap<indice>
TAP_IDX="$(cat /sys/class/net/macvtap-vm0/ifindex)"
echo "Interfaz macvtap lista en /dev/tap$TAP_IDX"

# 3. Abrir /dev/tap<indice> en el descriptor 3 y lanzar QEMU heredando ese descriptor
sudo bash -c "exec 3<>/dev/tap$TAP_IDX && exec qemu-system-x86_64 \
  -accel kvm -cpu host -m 2G -smp 2 \
  -drive file=$DISCO,format=qcow2,if=virtio \
  -device virtio-net-pci,netdev=n0,mac=$MAC_VM \
  -netdev tap,id=n0,fd=3" || true

# 4. Cuando apagás la VM (QEMU termina), borrar SOLO la interfaz virtual temporal del host
sudo ip link del macvtap-vm0
```

> **Nota:** los comandos `ip link del macvtap-vm0` y `ip link add` borran/crean únicamente la interfaz **virtual** temporal llamada `macvtap-vm0`; nunca tocan ni borran tu placa física `enp3s0`. Como es creada a mano con `ip link`, desaparece sola si reiniciás el host.

---

## El problema clásico: el host no puede comunicarse con la VM (y cómo arreglarlo)

### El síntoma

Con `macvtap` recién configurado vas a ver esto:

- Desde otra PC de tu LAN → hacés `ping` a la VM: **funciona**.
- Desde la VM → salís a Internet (`ping 1.1.1.1`): **funciona**.
- Entre dos VMs `macvtap` del mismo host (ambas en `mode bridge`): **se comunican entre sí**.
- **Desde el propio host** → hacés `ping` o `ssh` a la IP de la VM: **falla** (tiempo de espera agotado), y desde la VM al `ping` a la IP LAN del host también **falla**.

### Por qué pasa (no es un bug ni está roto)

1. Cuando el host quiere mandar un paquete a la VM, saca la trama por su placa física `enp3s0` hacia el switch/router con destino la MAC de la VM.
2. Un switch normal **no devuelve por el mismo puerto** una trama que acaba de recibir por ahí (eso se llama *hairpin* y los switches comunes lo tienen desactivado).
3. Por dentro del kernel, `enp3s0` y sus interfaces `macvtap` hijas **no se reenvían tramas entre sí** automáticamente: el reenvío interno en modo `bridge` ocurre únicamente **de una interfaz `macvtap` a otra** `macvtap`.

Resultado: host y VM quedan en la misma LAN, ven al router y ven a las demás PCs, pero están aislados entre ellos.

### Solución 1 (rápida para laboratorio): acceder por NAT o por Tailscale

Si lo único que querés es entrar por SSH a tu VM desde el host, muchas veces es más simple y robusto:
- Darle a la VM una **segunda** interfaz en modo `user` (NAT) o red NAT de libvirt solo para administración (`hostfwd`), dejando `macvtap` para el tráfico LAN; o
- Instalar [Tailscale](./guia-tailscale.md) en la VM y conectarte por su IP `100.x.x.x`.

### Solución 2 (manteniendo solo `macvtap`): darle al host su propia interfaz `macvtap`

El truco estándar documentado por libvirt/Linux es crear **una interfaz `macvtap` extra para el propio host** sobre la misma placa física y rutear por ella únicamente las IPs de tus VMs:

```bash
# Datos de ejemplo (reemplazar por los tuyos):
#   Placa física: enp3s0 (con la IP del host 192.168.1.100/24, que NO se toca)
#   IP de la VM:  192.168.1.50
#   IP libre para el macvtap del host: 192.168.1.250

# 1. Crear el macvtap del host en el mismo modo bridge
sudo ip link add link enp3s0 name macvtap-host type macvtap mode bridge
sudo ip link set dev macvtap-host up

# 2. Asignarle una IP /32 y agregar una ruta /32 específica hacia la VM por ese dispositivo
sudo ip addr add 192.168.1.250/32 dev macvtap-host
sudo ip route add 192.168.1.50/32 dev macvtap-host

# 3. Probar desde el host hacia la VM
ping -c 3 192.168.1.50
```

**Por qué funciona:** ahora el paquete del host hacia `192.168.1.50` no sale por `enp3s0` al switch, sino por `macvtap-host`. Como `macvtap-host` y la `macvtap` de la VM están en el mismo dominio interno `bridge` del kernel, el kernel se la entrega directo a la VM en memoria, sin pasar por el cable. Y la VM responde a `192.168.1.250` por el mismo camino interno. Usamos máscaras `/32` para agregar una ruta solo a esa VM sin modificar tu puerta de enlace por defecto ni la tabla principal del host.

**Para revertirlo (dejar al host como estaba):**

```bash
sudo ip route del 192.168.1.50/32 dev macvtap-host
sudo ip link del macvtap-host
```

> **Persistencia:** estas rutas e interfaces creadas con `ip` se pierden al reiniciar el host. Para hacerlas permanentes se las configura en NetworkManager/netplan o en un servicio systemd que las cree al inicio.

---

## Problemas conocidos y diagnóstico rápido

| Síntoma | Causa probable | Cómo verificarlo / solución |
|---|---|---|
| La VM no obtiene IP (`169.254.x.x` o sin IP) | Placa física Wi-Fi, nombre de interfaz física equivocado (`enp3s0` inexistente), o modo `vepa` con switch sin *hairpin*. | Correr `ip -br link` en el host. Confirmar que usaste la Ethernet cableada y `mode='bridge'`. Pedir IP de nuevo en el guest con `sudo dhclient`. |
| La VM tiene IP `192.168.1.x` pero no llega ni al router (`ping 192.168.1.1` falla) | Modo `private`/`vepa` mal elegido, o switch/router con *port security* que bloqueó la segunda MAC del puerto, o *MAC filtering* en el router. | Revisar config del router/switch (desactivar límite de 1 MAC por puerto para ese puerto), confirmar `mode='bridge'`. |
| Desde la VM entro a Internet, pero desde otra PC de la LAN no la veo | Aislamiento de clientes en el router (*AP/client isolation*), firewall dentro del guest, o ruta equivocada en la PC cliente. | Probar `sudo ufw status` / `sudo nft list ruleset` dentro de la VM; hacer `ip route` desde la PC cliente para verificar que están en la misma subred. |
| Desde el host no puedo hacer SSH a la VM, pero desde otra PC sí | Es la restricción normal de `macvtap` (host aislado de sus propios `macvtap`). | Aplicar la Solución 2 (`macvtap-host`) o usar Tailscale / una segunda NIC NAT. |
| En QEMU puro falla `sudo: unable to open /dev/tapX` o permiso denegado sin `sudo` | `/dev/tap<índice>` se crea por defecto con dueño `root` y permisos `0600`. | Ejecutar la creación y apertura del descriptor con `sudo` (como en el script de la Opción C) o ajustar dueño/grupo del nodo `/dev/tapX`. |
| Al apagar la VM desaparece `macvtap0` de `ip link` (cuando la creó libvirt) | Comportamiento normal de libvirt con `type='direct'`: crea la interfaz al arrancar la VM y la elimina al apagarla. | No hacer nada: se vuelve a crear automáticamente al encender la VM. |

---

## ¿Cuál elegir entonces? Regla práctica

- **Para instalar y aprender sin complicaciones (incluso en Wi-Fi):** quedate con **modo `user` / NAT**.
- **Para que una VM actúe como un servidor más de tu casa/oficina (que otras PCs entren a un servicio suyo) sin reconfigurar la red del host ni arriesgarte a quedarte sin SSH al host:** usá **`macvtap`** sobre cable Ethernet (y si también necesitás hablarle desde el propio host, agregale el `macvtap-host` de la Solución 2 o Tailscale).
- **Para un laboratorio con varias VMs y el host comunicándose libremente con todas sin trucos de ruteo, pudiendo administrar la red localmente:** usá **Bridge (`br0`)**.
