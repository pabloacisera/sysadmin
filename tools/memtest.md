# Memtest86+: Qué es, para qué sirve y cuándo NO usarlo

**Memtest86+** es una utilidad de diagnóstico de bajo nivel que arranca directo desde el hardware (sin cargar ningún sistema operativo) para someter los módulos de memoria RAM a pruebas intensivas de lectura y escritura.

---

## ✅ Para qué SÍ sirve
* **Diagnosticar pantallazos azules (BSOD) o congelamientos aleatorios:** Confirmar si las fallas de estabilidad de una PC se deben a un módulo de RAM defectuoso.
* **Detectar corrupción silenciosa de datos:** Identificar sectores de memoria dañados que provocan errores al descomprimir archivos o instalar programas.
* **Validar hardware nuevo o ampliaciones:** Testear módulos de RAM recién comprados o equipos usados antes de entregarlos a un cliente.
* **Probar perfiles de frecuencia (XMP / EXPO):** Verificar que la memoria sea 100% estable tras ajustar velocidades en la BIOS.

---

## ❌ Para qué NO sirve
* **Reparar la memoria RAM:** Es una herramienta exclusivamente de diagnóstico; si detecta errores en rojo, el módulo físico está dañado y debe reemplazarse.
* **Testear discos duros, GPU o fuente de poder:** Solo evalúa el subsistema de memoria RAM y su controlador en el procesador.
* **Diagnósticos rápidos de 2 minutos:** Para ser confiable necesita completar al menos **1 o 2 pasadas completas (Pass)**, lo que puede demorar entre 30 minutos y varias horas según la cantidad de GB instalados.
