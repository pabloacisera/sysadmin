# Red física: cables, medios y artefactos de red

Esta lección continúa el recorrido desde el adaptador de red (NIC) hacia afuera: qué cables y conectores transportan la señal (cobre y fibra), qué hace cada equipo de red (switch, router, punto de acceso, módem/ONT, firewall y patch panel), cómo se ordenan físicamente en una red de casa o pyme y cómo se diagnostica una falla física.

## Metadatos
* **Módulo:** 1 (Fundamentos, hardware, sistemas y operación)
* **Lección:** 04 de 09
* **Relacionados:** [Glosario](../glosario.md#términos), [Ruta de estudio de redes (NetAcad)](../network/guide.md), taller [Redes LAN, Caddy y Tailscale](../../workshop/taller_redes_lan_caddy_tailscale-v2.md), [NIC en 03](./03-hardware-pc.md#adaptador-de-red-nic-ethernet-y-wi-fi)

> **Navegación del módulo:** ← [03 · Hardware de PC](./03-hardware-pc.md) · [Índice del módulo](./README.md) · [05 · Servidores](./05-servidores.md) →

Para un SysAdmin, la red no es solo "Wi-Fi": es cableado, tarjetas, switches, routers y cómo todo eso conecta servicios. Esta lección cubre la **capa física y el rol básico** de cada artefacto.

> Para la ruta de estudio de redes (protocolos, direccionamiento, CCNA) ver [Ruta de estudio de redes](../network/guide.md). Para un laboratorio práctico de red local ver [Redes LAN, Caddy y Tailscale](../../workshop/taller_redes_lan_caddy_tailscale-v2.md).

## Cables y conectores

### Par trenzado de cobre (Ethernet)

El más común en LAN. Usa conectores **RJ45**. (Ver [par trenzado](../glosario.md#términos) y [Ethernet](../glosario.md#términos) en el glosario.) Usa conectores **RJ45**.

| Categoría | Uso típico |
|---|---|
| Cat5e | 1 GbE (hasta 100 m) |
| Cat6 | 1 GbE; 10 GbE en distancias cortas |
| Cat6A | 10 GbE hasta 100 m |
| Cat7/Cat8 | Casos específicos/datacenter (menos comunes en oficina) |

- **UTP/STP:** sin/con blindaje; el blindaje ayuda ante interferencia pero requiere puesta a tierra correcta.
- **Patch cord:** cable flexible para conectar equipo↔patch panel o equipo↔switch.
- **Cableado estructurado:** cableado fijo por paredes/canaletas que termina en rosetas y patch panels.

### Fibra óptica

Usa luz en vez de electricidad. Útil para largas distancias, alta velocidad y aislamiento eléctrico.

- **Multimodo (MM):** distancias cortas/medias dentro de edificio/datacenter.
- **Monomodo (SM):** largas distancias.
- **Conectores comunes:** LC (muy común en SFP), SC.
- **Transceiver SFP/SFP+:** módulo que va en el puerto SFP del switch/NIC (elegís SR/LR/DAC según medio).

### DAC y AOC

- **DAC (Direct Attach Copper):** cable de cobre con SFP+ fijo en puntas; barato y común para conectar switch↔servidor en el mismo rack.
- **AOC:** similar pero por fibra óptica.

## Artefactos de red (qué son y para qué sirven)

| Artefacto | Qué hace | Capa/rol simple |
|---|---|---|
| **Switch** | Conecta dispositivos dentro de una misma red local (LAN) reenviando tramas al puerto correcto | Capa 2 (L2); hay L3 también |
| **Router** | Conecta redes distintas y decide por dónde salir (enrutamiento) | Capa 3 |
| **Access Point (AP)** | Da acceso Wi-Fi a una red cableada | Puente inalámbrico a la LAN |
| **Modem / ONT** | Adapta el enlace del proveedor (ISP) a Ethernet | Enlace WAN/ISP |
| **Firewall (appliance)** | Filtra tráfico entre redes según reglas/políticas | Seguridad de red |
| **Controlador Wi-Fi** | Administra varios APs de forma centralizada | Gestión |
| **Patch panel** | Termina el cableado estructurado en un punto ordenado para parchear a switch | Organización física |

### Switch

Un switch recibe tramas Ethernet y las reenvía por el puerto donde está el destino (aprende MACs). Permite que muchos equipos compartan una LAN sin colisionar como en un hub viejo.

- **No administrable:** "enchufar y listo".
- **Administrable:** VLANs, STP, QoS, port mirroring, LACP, PoE, logs. Es lo normal en entornos serios.
- **PoE (Power over Ethernet):** el switch alimenta dispositivos por el cable UTP (APs, cámaras IP, teléfonos VoIP). Ver potencia/estándar (PoE/PoE+/PoE++).

### Router

Un router une redes diferentes (por ejemplo LAN ↔ Internet) y toma decisiones por IP/rutas. Suele hacer NAT en redes domésticas. En empresas puede ser un equipo dedicado o una función del firewall.

Diferencia rápida: **switch conecta equipos en la misma red; router conecta redes distintas**.

### Access Point

El AP convierte la red cableada en Wi-Fi. No es lo mismo que un "router Wi-Fi" doméstico (que suele incluir router+switch+AP+modem en una caja). En empresas, APs y controlador van separados.

### Modem / ONT

- **Módem cable/DSL:** adapta el medio del ISP.
- **ONT (fibra):** terminal óptico de red; convierte fibra a Ethernet.

### Firewall appliance

Dispositivo (o software dedicado) que controla tráfico entre zonas (LAN/WAN/DMZ) con reglas. Distinto del firewall del [SO](../glosario.md#términos) (host firewall) que corre en cada equipo.

### Patch panel

Panel con puertos RJ45 al frente y terminaciones al dorso donde llega el cableado fijo. Se conecta al switch con patch cords cortos. Ordena, evita dañar el cableado estructurado y facilita cambios.

## Topología física básica (casa/pyme)

```text
Internet/ISP
   |
Modem/ONT
   |
Router/Firewall
   |
Switch (LAN)
  | \  \ 
  |  \  Patch panel -> bocas de pared -> PCs
  |   \
  |    Access Point (Wi-Fi)
  |
Servidor / NAS
```

En un rack, el switch suele ir arriba (ToR), los servidores en el medio y el cableado va a patch panels. La lógica es la misma: enlace WAN, borde (router/firewall), distribución/acceso (switch), endpoints.

## Buenas prácticas de cableado

- Etiquetar ambos extremos (puerto, equipo, VLAN/uso).
- Respetar radio de curvatura; no tensar.
- Medir/usar cables de la longitud correcta.
- Separar energía y datos cuando corresponda.
- Probar cables (tester) ante fallas intermitentes.
- En racks: patch cords cortos, ordenar por colores/función si el equipo lo usa.

## Diagnóstico rápido de red física

1. ¿Link LED encendido en NIC/switch?
2. ¿Cable correcto y bien asentado? ¿probado?
3. ¿Puerto de switch correcto/VLAN correcta? (si es administrable)
4. ¿La NIC aparece en el SO? (`ip link`, `lspci`, `ethtool` en Linux)
5. ¿Velocidad/duplex negociados? (`ethtool`)
6. ¿Hay IP? ¿gateway? ¿DNS? (capa lógica, pero se verifica después de la física)

> Relacionado: [Memtest86+](../../tools/memtest.md) y [SystemRescue](../../tools/system-rescue.md) para diagnóstico general; para operación de red ver [Ruta de estudio de redes](../network/guide.md).

## Resumen: qué debe poder reconocer un SysAdmin en red física

- Red física: NIC, patch cord, patch panel, switch, router, AP, modem/ONT.

> Volvé a la lección [03 · Adaptador de red (NIC)](./03-hardware-pc.md#adaptador-de-red-nic-ethernet-y-wi-fi) para repasar cómo la placa de red encapsula tramas y convierte señales antes de salir por estos cables y equipos.

---

**Navegación:** [← 03 · Hardware de PC](./03-hardware-pc.md) · [Índice del módulo](./README.md) · [05 · Servidores →](./05-servidores.md)
