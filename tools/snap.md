# Snap

**Snap** es un sistema de paquetes que encapsula aplicaciones junto con todas sus dependencias y servicios internos en entornos aislados.

## ¿Para qué sirve?

- Instalar y actualizar software de forma autocontenida, con menor dependencia de las librerías del sistema.
- Gestionar servicios empaquetados por la propia aplicación (por ejemplo, servidores web o bases de datos incluidos en el snap).

**Siguiente lectura:** [Guía: Red, puertos y DNS en Nextcloud (Snap)](../docs/guides/guia-nextcloud.md)

## Guía rápida de administración

## 1. Consultar e instalar paquetes

* `snap list`: Muestra todos los paquetes Snap instalados, su versión y el publicador.
* `snap find <nombre>`: Busca paquetes disponibles en la tienda oficial de Snap.
* `sudo snap install <paquete>`: Instala un paquete nuevo en el sistema.
* `sudo snap refresh`: Actualiza todos los paquetes Snap instalados a su última versión.
* `sudo snap remove <paquete>`: Desinstala el paquete por completo y elimina sus servicios asociados.

## 2. Controlar servicios en segundo plano

Muchos paquetes Snap (como Nextcloud) incluyen sus propios servidores web o bases de datos internos.

* `sudo snap services`: Lista todos los servicios gestionados por Snap y muestra si están activos o detenidos.
* `sudo snap stop <paquete>`: Detiene temporalmente el paquete y todos sus servicios (libera los puertos ocupados).
* `sudo snap start <paquete>`: Inicia los servicios de un paquete detenido.
* `sudo snap restart <paquete>`: Reinicia los servicios del paquete para aplicar cambios de configuración.
* `sudo snap disable <paquete>`: Detiene el paquete y evita que arranque automáticamente al iniciar el servidor.
* `sudo snap enable <paquete>`: Vuelve a habilitar un paquete desactivado.

## 3. Configuración interna del paquete

* `sudo snap get <paquete>`: Muestra las variables de configuración internas expuestas por el paquete (puertos, modos, etc.).
* `sudo snap set <paquete> clave=valor`: Modifica un parámetro interno de configuración del paquete.
