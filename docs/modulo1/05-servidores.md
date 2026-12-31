# Servidores

Un servidor parte de los mismos bloques físicos que viste en las lecciones anteriores (placa madre, CPU, RAM, almacenamiento, fuente y NIC), pero está diseñado para operar sin parar (24/7), absorber fallas con redundancia y administrarse de forma remota incluso cuando el sistema operativo no responde.

## Metadatos
* **Módulo:** 1 (Fundamentos, hardware, sistemas y operación)
* **Lección:** 05 de 09
* **Relacionados:** [Glosario](../glosario.md#términos), [03 · Hardware de PC](./03-hardware-pc.md), [02 · Electrónica y electricidad](./02-electronica-y-electricidad.md), [04 · Redes físicas](./04-redes-fisicas.md), [RAID y HBA en el Glosario](../glosario.md#términos)

> **Navegación del módulo:** ← [04 · Redes físicas](./04-redes-fisicas.md) · [Índice del módulo](./README.md) · [06 · Sistemas operativos](./06-sistemas-operativos.md) →

## Un servidor también es una computadora

Un servidor es una computadora diseñada para atender solicitudes de otros equipos (clientes) a través de una red. Tiene los mismos bloques que una PC: placa madre, procesador, memoria, almacenamiento y fuente de alimentación. Lo que cambia es la escala, la redundancia y la forma de operarlo.

Está pensado para funcionar sin parar, atender muchas solicitudes simultáneas y administrarse de forma remota.

## Traslado de conceptos: PC vs servidor

| Parte | PC de escritorio | Servidor |
|---|---|---|
| Forma | Torre bajo el escritorio | Chasis plano montado en un rack, medido en U |
| Procesador | 1 CPU con pocos núcleos | 1 o más CPU con muchos núcleos y más canales de memoria |
| Memoria | RAM estándar | RAM ECC (y a menudo RDIMM/LRDIMM) |
| Almacenamiento | Uno o dos discos fijos | Bahías *hot-swap* en el frente, normalmente en RAID |
| Alimentación | Una fuente | Dos fuentes redundantes y reemplazables en caliente |
| Gestión | Teclado y monitor | Gestión remota BMC/IPMI/iDRAC/iLO: reiniciar y diagnosticar sin acceso físico |
| Uso | Interactivo, por horas | Continuo, 24/7 |

### Conceptos nuevos

- **ECC (Error Correcting Code):** memoria que corrige errores de un bit para evitar corrupción de datos.
- **RAID:** combinar varios discos para ganar velocidad, tolerancia a fallos o ambas.
- **Hot-swap:** cambiar un disco o una fuente con el equipo encendido.
- **BMC/IPMI:** controlador independiente en la placa que permite administrar el servidor aunque esté apagado o el SO colgado.
- **Backplane:** placa del frente del chasis que conecta las bahías de discos con la controladora/placa madre.

## RAID (lo esencial para operar)

RAID (*Redundant Array of Independent Disks*) combina discos físicos para presentar uno o más volúmenes.

| Nivel | Idea | Tolerancia | Nota |
|---|---:|---:|---|
| RAID 0 | *Striping* (reparte datos) | 0 discos | Más rápido, sin redundancia |
| RAID 1 | *Mirroring* (espejo) | 1 disco (en par) | Simple y seguro |
| RAID 5 | Paridad distribuida | 1 disco | Buen balance; rebuild costoso |
| RAID 6 | Doble paridad | 2 discos | Más seguro con discos grandes |
| RAID 10 (1+0) | Espejo + stripe | 1 por espejo (depende) | Buen rendimiento y tolerancia |

- **Hardware RAID:** controladora dedicada, caché y a veces BBU/supercap. El SO ve un volumen.
- **Software RAID:** lo maneja el SO (mdadm/ZFS). Más flexible, usa CPU/RAM del sistema.
- **HBA:** adaptador que expone discos "tal cual" a la controladora/SO (típico con ZFS/RAID por software).
- **Hot spare:** disco de reserva que entra en rebuild automático.
- **Rebuild:** reconstrucción tras fallo; durante el rebuild el arreglo queda vulnerable.

RAID no reemplaza backups: protege de caída de disco, no de borrado, ransomware o corrupción lógica.

## CPU, memoria y confiabilidad en servidor

- **Multi-socket:** más de un CPU físico en la misma placa; cada CPU tiene su memoria local.
- **NUMA (concepto):** acceder a memoria "local" del CPU es más rápido que a la del otro socket.
- **Más canales de memoria:** más ancho de banda para cargas paralelas.
- **RAS:** features de confiabilidad (ECC, scrubbing, spare ranks) para operar 24/7.

## Almacenamiento en servidor

- **Bahías hot-swap y caddies:** permiten cambiar un disco sin apagar.
- **Backplane:** interconecta bahías con la controladora; puede tener LEDs de estado/fallo.
- **SAS:** interfaz común en servidores (robusta, expande por expansores); convive con SATA. NVMe también se usa (U.2/U.3).
- **Controladora RAID vs HBA:** decidir según si querés RAID por hardware o por software.

## Gestión remota (BMC/IPMI/Redfish)

El BMC (*Baseboard Management Controller*) es una computadora chica dentro del servidor, con su propia red/firmware. Permite:

- Encender/apagar/resetear aunque el SO no responda.
- Consola remota (KVM over IP) y montaje de ISO virtual.
- Ver sensores (temperatura, ventiladores, voltajes, PSU).
- Acceso por interfaz web, IPMI o Redfish; nombres comerciales: iDRAC (Dell), iLO (HPE), etc.

También existe el acceso por **consola serial** (puerto COM/USB-serial) y el "crash cart" (monitor+teclado físico) para emergencias.

Buenas prácticas: poner la interfaz de gestión en red separada, credenciales fuertes y firmware actualizado.

## Form factors de servidor

- **Torre (tower):** como una PC grande; oficina pequeña.
- **Rack:** chasis horizontal para rack (1U/2U/4U).
- **Blade:** módulos que comparten chasis, energía y red; alta densidad.

## Qué es un rack

Un rack es un bastidor o armario metálico estandarizado donde se montan servidores, switches, almacenamiento, PDU y UPS en una sola estructura ordenada. Tiene 19 pulgadas de ancho entre rieles.

<img src="../../statics/rack.png" width="900">

### La unidad de rack (U)

La altura se mide en unidades de rack: 1U equivale a 1,75 pulgadas, es decir, 44,45 mm. Cada equipo ocupa 1U, 2U, 4U o más. Un rack estándar de 42U puede alojar más de 30 equipos, según su configuración.

## Qué se ve en un rack

De arriba hacia abajo, lo habitual es:

- Switches de acceso, normalmente arriba (*top of rack*).
- Paneles de parcheo (*patch panels*) y cableado ordenado.
- Servidores de 1U y 2U apilados.
- Equipos de almacenamiento (*storage*), con muchas bahías de disco.
- UPS (sistema de alimentación ininterrumpida) en la parte baja, por su peso.

A los costados o atrás van las PDU (regletas de distribución eléctrica). Suelen ser dos por rack para alimentación redundante A+B, y las verticales no ocupan espacio U.

## Cómo se organiza un rack

| Elemento | Función |
|---|---|
| Rieles verticales | Postes con agujeros donde se atornillan los equipos |
| Rieles deslizantes | Permiten sacar el servidor como un cajón para repararlo |
| PDU | Reparte la energía a cada equipo |
| UPS | Respalda la energía ante cortes |
| Switch | Conecta los servidores entre sí y con la red |
| Patch panel | Ordena la terminación de los cables de red |
| Organizadores de cable | Mantienen el cableado ordenado y el flujo de aire libre |

El flujo de aire también importa: normalmente los equipos toman aire frío por el frente y expulsan aire caliente por atrás. Los centros de datos separan "pasillo frío" y "pasillo caliente".

## Energía y ambiente en rack

- **PDU:** regleta de rack (básica, medida o conmutada). No es lo mismo que un UPS.
- **UPS:** batería/energía de respaldo para cortes y microcortes; da tiempo a apagar ordenadamente.
- **A+B:** dos alimentaciones independientes (dos PDU, idealmente dos fuentes distintas) para redundancia.
- **Puesta a tierra:** importante para seguridad y reducción de ruido eléctrico.
- **Calor:** revisar ventilación, no tapar ingresos, respetar pasillo frío/caliente cuando exista.

## Dentro del servidor

Un servidor de rack de 1U o 2U contiene los mismos componentes que viste antes, adaptados:

- Placa madre con uno o dos zócalos de CPU y muchas ranuras DIMM.
- Procesadores con muchos núcleos y canales de memoria.
- RAM ECC registrada (RDIMM).
- Discos en bahías frontales, con backplane.
- Ventiladores de alta velocidad en fila, porque el chasis es muy plano.
- Dos fuentes redundantes en la parte trasera.
- Tarjetas PCIe para red, RAID/HBA o aceleradores (por ejemplo, GPU).
- Controlador BMC para gestión remota.

La CPU, la RAM y los buses PCIe trabajan igual que en una PC. Cambia la cantidad, la redundancia y la capacidad de reemplazar piezas sin apagar.

## Resumen: qué debe poder reconocer un SysAdmin en servidores

- Diferencias PC/servidor: redundancia, hot-swap, ECC, BMC, rack.

## Fuentes consultadas

- HPE: [¿Qué es un rack de servidores?](https://www.hpe.com/lamerica/es/what-is/server-rack.html)
- FS: [Rack Units explained](https://www.fs.com/blog/rack-units-explained-u-height-and-sizing-guide-4260.html)
- Eaton: [Rack PDU basics](https://www.eaton.com/us/en-us/products/backup-power-ups-surge-it-power-distribution/rack-pdu-basics.html)
- Dell: [iDRAC (BMC) overview](https://www.dell.com/support/kbdoc/en-us/000178115/idrac-overview)
- Intel: [IPMI basics](https://www.intel.com/content/www/us/en/products/docs/servers/ipmi/ipmi-home.html)
- SNIA: [RAID overview](https://www.snia.org/education/what-is-raid)

---

**Navegación:** [← 04 · Redes físicas](./04-redes-fisicas.md) · [Índice del módulo](./README.md) · [06 · Sistemas operativos →](./06-sistemas-operativos.md)
