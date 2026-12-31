# Nociones generales de SysAdmin y alcance de infraestructura

## Metadatos
* **Módulo:** 1 (Fundamentos, hardware, sistemas y operación)
* **Lección:** 01 de 09
* **Relacionados:** [Glosario](../glosario.md#términos), programa del curso [Mes 1](../programa-sysadmin-n1-n2-8-meses-actualizado.md), siguiente [02 · Electrónica y electricidad](./02-electronica-y-electricidad.md)

> **Navegación del módulo:** [Índice del módulo](./README.md) · [02 · Electrónica y electricidad](./02-electronica-y-electricidad.md) →

## Administrador de Sistemas

### Nociones generales

**Concepto**

Es el profesional encargado de instalar, configurar, mantener, asegurar y operar servidores, sistemas operativos, redes internas y servicios de infraestructura para que las aplicaciones y los usuarios trabajen de forma continua y segura.

## Alcance de la Infraestructura TI (Rol de SysAdmin)

El **Administrador de Sistemas (SysAdmin)** o Ingeniero de Infraestructura es el profesional encargado de instalar, configurar, mantener, asegurar y operar la base tecnológica para que las aplicaciones y los usuarios trabajen de forma continua y segura.

A continuación se detalla qué abarca exactamente el concepto de "infraestructura" y cómo se delimitan las responsabilidades frente a otras áreas especializadas.

---

### 1. Persistencia y Bases de Datos
En infraestructura, la persistencia se enfoca en el almacenamiento de datos a nivel de hardware/sistema operativo y en la disponibilidad del servicio.

* **Responsabilidad de Infraestructura (SysAdmin):**
  * **Almacenamiento:** Gestión de discos, arreglos RAID, servidores NAS/SAN y volúmenes en la nube.
  * **Despliegue de motores:** Instalación del software de base de datos (PostgreSQL, MySQL, SQL Server) y asignación de recursos (CPU, RAM, almacenamiento).
  * **Continuidad:** Automatización de copias de seguridad (*backups*) a nivel de servidor o máquina virtual y gestión de puertos de red.
* **Límite con el DBA (Administrador de Bases de Datos):**
  * El diseño de esquemas/tablas, la optimización de consultas lentas (SQL), la gestión de índices y la replicación lógica de los datos corresponden al **DBA** (aunque en empresas pequeñas el SysAdmin suele cubrir lo básico).

### 2. Ciberseguridad
La seguridad es transversal, pero en infraestructura se aborda desde la prevención técnica y el endurecimiento de los sistemas (*Hardening*).

* **Responsabilidad de Infraestructura (SysAdmin):**
  * **Hardening:** Cierre de puertos innecesarios, desactivación de servicios prescindibles y aplicación de parches de seguridad del sistema operativo.
  * **Perímetro y cifrado:** Configuración de *firewalls* (locales y de red), gestión de VPNs y renovación de certificados SSL/TLS.
  * **Control de acceso:** Administración de usuarios, grupos y políticas de contraseñas.
* **Límite con Ciberseguridad (SecOps / Blue Team):**
  * El monitoreo activo de amenazas en tiempo real (SIEM), las auditorías de penetración (*pentesting*), el análisis forense y la respuesta ante incidentes críticos corresponden al equipo de **Ciberseguridad**.

### 3. Servicios Core de Infraestructura
Son los servicios base que permiten que la red interna y las aplicaciones funcionen de manera transparente para el usuario:

* **Servicios de Identidad y Directorio:** Gestión de Active Directory (Windows) o LDAP (Linux) para centralizar la autenticación y los permisos en la red.
* **Servicios de Red:** Configuración y mantenimiento de servidores DNS (resolución de nombres de dominio) y DHCP (asignación automática de direcciones IP).
* **Virtualización y Contenedores:** Administración de hipervisores (VMware, Proxmox, Hyper-V) para máquinas virtuales y motores de contenedores (como Docker) donde se alojan las aplicaciones.
* **Servidores Web y Proxies:** Configuración base de Nginx, Apache o IIS para exponer aplicaciones internas o hacia internet, incluyendo balanceo de carga básico.
* **Monitoreo y Observabilidad:** Implementación de herramientas (como Zabbix, Prometheus o Nagios) para vigilar el consumo de recursos y alertar ante caídas de servidores o servicios.

---

**Navegación:** [Índice del módulo](./README.md) · [02 · Electrónica y electricidad →](./02-electronica-y-electricidad.md)
