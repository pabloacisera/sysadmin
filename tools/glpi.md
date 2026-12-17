# Mapa Curricular de GLPI (Enfoque SysAdmin N1–N2)

## ¿Qué es GLPI?

**GLPI (*Gestionnaire Libre de Parc Informatique*)** es una plataforma web de código abierto (licencia GNU GPL) y autoalojable (*self-hosted*) diseñada para centralizar dos pilares de la administración de sistemas:

1. **ITSM / Service Desk (Mesa de Ayuda):** Gestiona de forma estructurada todo el ciclo de vida del soporte técnico bajo buenas prácticas **ITIL** (Incidencias `INC`, Requerimientos `REQ`, Problemas `PRB` y Cambios `CHG`), incluyendo acuerdos de nivel de servicio (SLA), reglas de automatización y portal de autoservicio para usuarios finales.
2. **ITAM / CMDB (Inventario y Gestión de Activos):** Mantiene un registro actualizado de toda la infraestructura física y lógica de la organización (servidores, computadoras, red, software, licencias, certificados SSL, dominios y contratos), permitiendo vincular cada ticket con el equipo o servicio exacto que está fallando.

### ¿Por qué es fundamental para un SysAdmin N1–N2?

* **Elimina el soporte informal:** Reemplaza los pedidos dispersos por correo o mensajería por tickets trazables con prioridad, responsable y tiempos medibles.
* **Conecta falla con infraestructura:** Cuando entra un ticket, el técnico puede ver inmediatamente qué hardware, sistema operativo, software o contrato tiene asociado ese usuario o servidor.
* **Escala de lo reactivo a lo preventivo:** Permite detectar incidentes repetitivos para investigar su causa raíz (`PRB`), planificar mejoras controladas (`CHG`) y documentar soluciones reutilizables en la Base de Conocimiento.

En GLPI, la interfaz se organiza en **6 categorías principales**, pero su aprendizaje e implementación siguen un **orden operativo** (de cimientos hacia operación diaria), no el orden visual del menú lateral.

## Orden real de aprendizaje (de cimientos a operación)

| Etapa | Categoría del menú | Por qué va en este momento | Rol principal |
| :---: | :--- | :--- | :--- |
| **1** | **Configuración** | Define los catálogos, tiempos (SLAs) y reglas globales antes de crear datos. | Admin / N2 |
| **2** | **Administración** | Define quién entra, a qué área pertenece y cómo se enrutan los tickets. | Admin / N2 |
| **3** | **Activos** | Carga el hardware/software (CMDB) que luego dará soporte a los tickets. | N1 (consulta) / N2 (carga) |
| **4** | **Gestión** | Conecta infraestructura lógica (dominios, BD, certificados) y contratos con los activos. | N2 |
| **5** | **Soporte** | Es el núcleo operativo diario: tickets (`INC`/`REQ`), problemas (`PRB`) y cambios (`CHG`). | **N1 y N2 (diario)** |
| **6** | **Herramientas** | Documenta soluciones (Base de conocimiento) y genera reportes/búsquedas guardadas. | **N1 y N2 (diario)** |

---

## Desglose detallado por categoría

### 1. Configuración (Los cimientos del sistema)
* **Imprescindible para N2 / Admin:**
  * **Menús desplegables (*Dropdowns*):** Aquí viven las **Categorías ITIL** (ej. `Redes > VPN`, `Hardware > Impresoras`), **Ubicaciones** (sedes/pisos), **Estados** (En producción, En reparación, Baja) y **Tipos/Modelos**. Sin esto, los tickets y activos quedan sin clasificar.
  * **Niveles de servicio (SLA / OLA):** Creación de calendarios laborales (ej. Lunes a Viernes 08:00–18:00) y acuerdos de tiempo máximo de respuesta (FRT) y resolución (TTR) según prioridad (`P1`–`P4`).
  * **Notificaciones y Receptores:** Cómo GLPI envía correos al abrir/cerrar tickets y cómo convierte correos entrantes (ej. `soporte@empresa.com`) en tickets automáticos.
  * **Acciones automáticas (*Cron* interno):** Tareas en segundo plano que calculan vencimientos de SLA, recolectan correos y cierran tickets resueltos tras X días.
  * **General / Seguridad:** Ajustes básicos de sesión, políticas de contraseñas y URL base de la instancia.
* **Qué dejar para después:** *Definiciones de activos* (tipos personalizados nuevos), *Webhooks*, *Clientes OAuth*, *Enlaces externos* y *Complementos (Plugins)*.

---

### 2. Administración (Quién opera y cómo se automatiza)
* **Imprescindible para N2 / Admin:**
  * **Entidades:** Cómo dividir la organización jerárquicamente (ej. `Entidad Raíz > Sede Central / Sucursal`) para aislar tickets, técnicos y activos.
  * **Usuarios, Grupos y Perfiles:** Crear técnicos (`Technician`), usuarios finales (`Self-Service`), y grupos resolutores (`Soporte N1`, `Infraestructura N2`, `Redes`).
  * **Reglas (*Rules*):** El motor más potente de GLPI para N2. Permite automatizar el triaje: *"Si el ticket entra con categoría `Redes`, asignarlo al grupo `Infraestructura N2` y aplicar `SLA P2`"*, o asignar inventario entrante a su entidad correcta.
  * **Formularios (Novedad clave en GLPI 11/12):** Crear formularios amigables para el portal *Self-Service* (ej. *"Solicitud de nuevo puesto de trabajo"* con campos obligatorios) que al enviarse crean un ticket estructurado.
  * **Inventario (Agentes):** Configuración de recepción de datos desde *GLPI Agent* y reglas de importación/fusión para no duplicar equipos.
  * **Cola de notificación y Registros (*Logs*):** Troubleshooting básico de N2 cuando no sale un correo o para auditar quién modificó un registro.
* **Qué dejar para después:** *Diccionarios* (normalización masiva de nombres de software/fabricantes).

---

### 3. Activos (Inventario físico y lógico — CMDB)
* **Imprescindible para N1 y N2:**
  * **Computadoras y Software:** El corazón de la CMDB. Un **N1** lo consulta cada vez que recibe un ticket para ver qué PC tiene el usuario, qué sistema operativo corre y qué programas tiene instalados; un **N2** gestiona los agentes que lo alimentan.
  * **Dispositivos de red e Impresoras:** Switches, routers, access points e impresoras de red (se pueden inventariar por SNMP con *GLPI Agent*).
  * **Tablero y Global:** Vista general del parque informático y búsqueda transversal por número de serie, IP o etiqueta de inventario.
* **Útil en infraestructura (N2):** *Racks*, *Recintos* y *PDUs* (para documentar el cuarto de servidores / datacenter) y *Activos no gestionados* (dispositivos detectados en la red por SNMP que aún no fueron clasificados).
* **Qué ignorar salvo requerimiento puntual:** *Cartuchos*, *Consumibles*, *Teléfonos*, *Dispositivos pasivos*, *Cables* y *Tarjeta SIM elementos*.

---

### 4. Gestión (Infraestructura lógica y ciclo de vida contractual)
*Nota: Mientras Administración controla permisos y usuarios del sistema, Gestión administra el **contexto administrativo y lógico** de los activos.*
* **Imprescindible para N2 (Infraestructura):**
  * **Certificados, Dominios, Aplicaciones y Bases de datos:** Permite registrar qué certificados SSL vencen pronto (disparando alertas preventivas), qué dominios existen, y mapear qué aplicaciones corren sobre qué servidores y bases de datos.
  * **Centros de cómputos y Clústeres:** Para documentar hipervisores (Proxmox, VMware) y nodos virtuales.
* **Útil para N1 / N2 / Compras:**
  * **Licencias, Contratos, Proveedores y Documentos:** Saber cuántas licencias de software quedan libres, cuándo vence la garantía de un servidor o qué proveedor atiende el soporte de internet.
* **Qué ignorar por ahora:** *Presupuestos*, *Contactos* (salvo contactos de proveedores) y *Líneas telefónicas*.

---

### 5. Soporte (El día a día de N1 y N2)
*Esta es la sección donde se concentra el 80 % de la operación diaria en un puesto de soporte.*
* **Imprescindible para N1 y N2:**
  * **Tickets y Crear ticket:** Dominar el flujo completo: diferenciar **Incidencia** (`INC`) vs. **Requerimiento** (`REQ`), matriz de **Impacto × Urgencia = Prioridad**, añadir **Seguimientos** (comunicación con usuario), **Tareas** (trabajo técnico con tiempo invertido), vincular el **Activo afectado**, escalar a grupo N2, proponer **Solución** y cerrar.
  * **Problemas (`PRB`):** Usado por N2 para agrupar varios tickets recurrentes, documentar el análisis de causa raíz (RCA) y vincular la solución definitiva.
  * **Cambios (`CHG`):** Usado por N2 para planificar intervenciones con impacto (plan de despliegue, plan de *rollback*, checklist y aprobaciones).
  * **Planificación y Estadísticas:** Calendario de tareas asignadas a técnicos y métricas de cumplimiento de SLA / tickets resueltos por grupo.
* **Útil para mantenimiento preventivo (N2):** *Tickets recurrentes* y *Cambios recurrentes* (ej. ticket automático semanal para verificar backups o mensual para aplicar parches).
* **Catálogo de servicios:** Vista unificada de los formularios y categorías disponibles para solicitar servicios.

---

### 6. Herramientas (Conocimiento y productividad)
* **Imprescindible para N1 y N2:**
  * **Base de conocimientos (*Knowledge Base*):** Vital para N1 (buscar soluciones rápidas documentadas por N2 y compartirlas en un clic dentro de un ticket) y para N2 (redactar procedimientos internos y FAQs públicas para *Self-Service*).
  * **Búsquedas guardadas:** Crear filtros personalizados (ej. *"Mis tickets abiertos ordenados por vencimiento de SLA"* o *"Tickets sin asignar en N1"*) y fijarlos en el panel lateral para agilizar la atención.
  * **Informes:** Reportes rápidos de hardware, software y tickets sin necesidad de exportar la base de datos.
* **Qué dejar para después:** *Proyectos* (gestión de tareas tipo Gantt/Kanban), *Recordatorios*, *Fuentes RSS* y *Reservas* (préstamo de salas o notebooks).

* **Siguiente lectura:** [Guía de estudio](../docs/guides/sistema-glpi.md)