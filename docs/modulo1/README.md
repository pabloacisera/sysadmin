# Módulo 1 — Fundamentos de SysAdmin, hardware, sistemas y operación

Índice del Módulo 1 del curso (corresponde al **Mes 1** del [programa actualizado](../programa-sysadmin-n1-n2-8-meses-actualizado.md)). Las lecciones se leen en orden numérico: cada archivo indica en sus metadatos y en su barra de navegación cuál va antes y cuál sigue.

## Orden de estudio

| Orden | Lección | Qué aprendés |
|---|---|---|
| 01 | [Nociones generales de SysAdmin y alcance de infraestructura](./01-nociones-generales-sysadmin.md) | Qué hace un SysAdmin y cómo se delimita su responsabilidad frente a otras áreas de TI. |
| 02 | [Electrónica y electricidad para SysAdmin](./02-electronica-y-electricidad.md) | Tensión, corriente, resistencia y potencia; VRM, MOSFET, bobinas, capacitores y fuente (PSU); seguridad eléctrica y ESD. |
| 03 | [Hardware de PC](./03-hardware-pc.md) | Placa madre, chipset, PCIe, CPU, RAM, almacenamiento, GPU, refrigeración, arranque/UEFI, periféricos, diagnóstico físico y adaptador de red (NIC Ethernet/Wi-Fi). |
| 04 | [Red física: cables, medios y artefactos](./04-redes-fisicas.md) | Par trenzado y categorías, fibra óptica, DAC/AOC, switch, router, AP, módem/ONT, firewall, patch panel, topología y diagnóstico físico de red. |
| 05 | [Servidores](./05-servidores.md) | Diferencias PC vs. servidor, ECC, RAID, hot-swap, BMC/IPMI/Redfish, racks 19", U, PDU/UPS y refrigeración en rack. |
| 06 | [Sistemas operativos](./06-sistemas-operativos.md) | Qué es un SO, kernel, procesos y servicios, familias, licencias y rutina de operación (acceso remoto, firewall). |
| 07 | [Instalación y arranque](./07-instalacion-y-arranque.md) | Arranque paso a paso, BIOS/UEFI, preparar USB de instalación, instalar un SO, particiones y diagnóstico de arranque. |
| 08 | [ITSM, ITIL y Gestión de Tickets](./08-itsm-itil-y-tickets.md) | Gestión de servicios de TI, tipos de ticket, prioridad, SLA, ciclo de vida y herramienta GLPI. |
| 09 | [Documentación](./09-documentacion.md) | Bitácoras, runbooks, SOP, post-mortems, guías y ADR; flujos dinámicos y trazabilidad con `Anterior`/`Siguiente`/`Relacionados`. |

## Cómo se conecta con el resto del repositorio

- **Glosario canónico:** [Glosario](../glosario.md).
- **Siguiente paso sugerido tras la lección 04:** [Ruta de estudio de redes (NetAcad)](../network/guide.md) y el taller práctico [Redes LAN, Caddy y Tailscale](../../workshop/taller_redes_lan_caddy_tailscale-v2.md).
- **Guías prácticas, herramientas y operación real:** viven en `docs/guides/`, `tools/` y `ops/` según [ESTRUCTURA.md](../../ESTRUCTURA.md), y cada lección las enlaza desde `Relacionados`.
- **Recorrido completo del curso:** [guide.md](../../guide.md).
