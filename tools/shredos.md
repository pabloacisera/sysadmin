# ShredOS: Qué es, para qué sirve y cuándo NO usarlo

**ShredOS** es una distribución Linux minimalista dedicada exclusivamente al **borrado seguro e irreversible de discos** mediante la herramienta `nwipe` (sucesora moderna del clásico DBAN).

---

## ✅ Para qué SÍ sirve
* **Dar de baja o vender equipos de clientes/empresas:** Garantizar que nadie pueda recuperar documentos, contraseñas o datos sensibles usando software forense.
* **Cumplimiento de normativas de seguridad:** Realizar borrados certificados bajo estándares reconocidos (DoD 5220.22-M, Gutmann, PRNG o rellenado de ceros).
* **Limpiar múltiples discos en simultáneo:** Permite seleccionar varios discos conectados y borrarlos en paralelo con registro de auditoría en PDF o texto.
* **Eliminar malware persistente a nivel de sectores:** Limpiar por completo el MBR/GPT y todas las particiones ocultas de un disco comprometido.

---

## ❌ Para qué NO sirve
* **Formateo rápido para reinstalar Windows/Linux:** Tarda horas en sobrescribir todo el disco; si solo vas a reinstalar el sistema en la misma PC, basta con formatear desde el instalador.
* **Borrar archivos o carpetas individuales:** Destruye el contenido completo de unidades físicas enteras (`/dev/sda`, `/dev/nvme0n1`), no selecciona archivos sueltos.
* **Uso óptimo en unidades SSD/NVMe modernas (con desgaste innecesario):** Sobrescribir múltiples pasadas en un SSD consume ciclos de vida de las celdas NAND; en SSDs modernos suele preferirse el comando *Secure Erase* / *NVMe Format* desde SystemRescue.
