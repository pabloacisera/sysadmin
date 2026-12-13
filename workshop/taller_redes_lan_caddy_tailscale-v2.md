# Guía de Laboratorio: Exposición de Servicios Internos (LAN y Tailscale)

## Objetivo del Taller
Desplegar un servicio web local con certificado **HTTPS** utilizando **Caddy** y resolver su acceso mediante un nombre de dominio interno. El ejercicio se divide en dos escenarios reales para comparar cómo se administra la red en cada caso:
1. **Red Física Aislada (LAN):** Utilizando un router real (sin internet) para administrar direcciones IP (DHCP), resolver nombres mediante un servidor DNS local (`dnsmasq`) y asegurar la persistencia tras reinicios.
2. **Red Overlay sobre Internet (Tailscale):** Conectando las máquinas a través de redes móviles independientes (CGNAT) sin necesidad de configurar routers ni archivos `hosts`.

---

## Materiales Necesarios
* **2 Laptops** (Rol A: Servidor inicial / Rol B: Cliente inicial).
* **1 Router** (con puertos LAN disponibles; no requiere conexión a internet).
* **2 Cables de red** (Ethernet / UTP).
* **2 Teléfonos celulares** con datos móviles (para la Etapa 2).

---

## Etapa 1: Red Local Física (Sin Internet)
*En esta etapa simularán la red interna de una oficina. Primero pondrán en marcha el servicio usando las direcciones dinámicas asignadas por el router para validar la conectividad y luego endurecerán la infraestructura para que sobreviva a reinicios o cortes de energía.*

### Paso 1: Conexión física y prueba inicial por DHCP
1. **Desconecten el Wi-Fi** de ambas laptops para evitar que el sistema intente enviar tráfico por otra interfaz o genere conflictos de rutas.
2. Conecten ambas laptops a los puertos **LAN** (generalmente amarillos o numerados del 1 al 4) del router usando los cables de red. Dejen el puerto **WAN / Internet** vacío.
3. Verifiquen en ambas máquinas que hayan recibido una dirección IP automática por DHCP (por ejemplo: `192.168.1.100` para el **Alumno A - Servidor** y `192.168.1.101` para el **Alumno B - Cliente**).
4. Hagan un `ping` desde el cliente hacia la IP dinámica actual del servidor (`ping 192.168.1.100`) para confirmar que existe conectividad física en la LAN.

### Paso 2: Configuración del DNS en el Router (Primera prueba)
1. Ingresen al panel de administración del router desde el navegador web (habitualmente `http://192.168.1.1` o `http://192.168.0.1`).
2. En la configuración del servidor **DHCP** del router, establezcan como **DNS Primario** la IP dinámica que recibió la laptop del Alumno A (`192.168.1.100`).
3. Guarden los cambios en el router y desconecten/reconecten el cable de red de la Laptop Cliente (Alumno B) para que tome el nuevo servidor DNS.

### Paso 3: Despliegue de servicios en la Laptop Servidor (Alumno A)
1. **Servicio Web de prueba:** Levanten una aplicación web sencilla o un servidor HTTP local en un puerto interno (ejemplo: puerto `8080`).
2. **Servidor DNS (`dnsmasq`):**
   * Configuren `dnsmasq` para que resuelva el dominio interno `app.empresa.local` apuntando a la IP actual del servidor (`192.168.1.100`).
   * Ejemplo de línea en `/etc/dnsmasq.conf`:
     ```text
     address=/app.empresa.local/192.168.1.100
     ```
   * Reinicien el servicio `dnsmasq` y asegúrense de que esté escuchando en el puerto `53`.
3. **Proxy Inverso con HTTPS (Caddy):**
   * Creen un archivo `Caddyfile` con la siguiente estructura:
     ```caddyfile
     app.empresa.local {
         tls internal
         reverse_proxy localhost:8080
     }
     ```
   * Inicien Caddy. Como el dominio `.local` no es público, Caddy generará su propia Autoridad Certificadora (CA) local.
   * Exporten el certificado raíz generado por Caddy (`root.crt`, ubicado habitualmente en `/var/lib/caddy/.local/share/caddy/pki/authorities/local/root.crt` o en la carpeta de datos del usuario que ejecuta Caddy) y compártanlo con el Alumno B.

### Paso 4: Validación funcional desde la Laptop Cliente (Alumno B)
1. **Sin modificar el archivo `/etc/hosts`**, ejecuten una consulta DNS desde la terminal (`nslookup app.empresa.local` o `dig app.empresa.local`) y comprueben que responde con `192.168.1.100`.
2. Instalen el certificado raíz (`root.crt`) de Caddy en el almacén de certificados de confianza del sistema operativo o navegador del cliente.
3. Abran el navegador e ingresen a `https://app.empresa.local`.
4. **Criterio de éxito:** La aplicación carga correctamente, el navegador muestra el candado de conexión segura sin advertencias y no se tocó el archivo `hosts` del cliente.

### Paso 5: Aseguramiento de Persistencia (Solución al problema de la IP dinámica)
*Una vez comprobado que toda la cadena funciona, surge un problema crítico de producción: **¿Qué pasa si se reinicia el servidor o hay un corte de luz?** Al depender de una IP dinámica (DHCP), el router podría asignarle al servidor una IP diferente al volver a encenderse (por ejemplo, `192.168.1.105`). Si eso ocurre, tanto el DNS configurado en el router como el registro en `dnsmasq` quedarán apuntando a una dirección vieja y el servicio dejará de funcionar.*

Para garantizar que la infraestructura sobreviva a cualquier reinicio sin volver a tocar la configuración, implementen una de las siguientes soluciones definitivas en el servidor:

1. **Opción A — Reserva de IP en el Router (DHCP Reservation / Address Reservation):**
   * Busquen la dirección física (**MAC Address**) de la placa de red cableada de la **Laptop Servidor (Alumno A)**.
   * En el panel del router (sección DHCP), vinculen esa dirección MAC a una IP fija dedicada (por ejemplo: `192.168.1.50`).
   * Actualicen el DNS Primario del router y el archivo `/etc/dnsmasq.conf` para que apunten a esa nueva IP fija (`192.168.1.50`).
   * *Ventaja:* El servidor sigue obteniendo su red por DHCP de forma automática, pero el router guarda la regla en su memoria no volátil y siempre le entrega exactamente la misma IP.

2. **Opción B — IP Estática manual en el Servidor (fuera del rango DHCP):**
   * Verifiquen en el router cuál es el rango de IPs automáticas que reparte el DHCP (por ejemplo: de `192.168.1.100` a `192.168.1.200`).
   * Configuren la interfaz cableada de la **Laptop Servidor** con una IP manual fuera de ese rango para evitar colisiones (por ejemplo: `192.168.1.50`, máscara `255.255.255.0`).
   * Actualicen el DNS Primario del router y el archivo `/etc/dnsmasq.conf` a `192.168.1.50`.
   * *Ventaja:* El servidor conserva su dirección IP de forma autónoma sin depender de las tablas DHCP del router.

3. **Prueba de fuego:** Reinicien el router o desconecten y vuelvan a conectar el cable de red del servidor, y verifiquen que `https://app.empresa.local` sigue respondiendo en el cliente sin modificar ningún archivo.

---

## Etapa 2: Red Overlay sobre Datos Móviles (Tailscale)
*En esta etapa desconectarán la infraestructura física para conectar las máquinas a través de internet usando redes móviles (CGNAT), invirtiendo los roles.*

### Paso 1: Cambio de conectividad
1. Desconecten los cables de red de ambas laptops.
2. Activen la zona Wi-Fi (Hotspot) o anclaje USB en cada teléfono celular y conecten cada laptop a su propio celular.
3. Inicien **Tailscale** en ambas laptops dentro de la misma red (Tailnet). Anoten la IP virtual (`100.x.y.z`) y el nombre de máquina asignado a cada equipo.

### Paso 2: Cambio de roles — Nuevo Servidor (Alumno B)
1. En la laptop del **Alumno B**, levanten el servicio web de prueba en el puerto `8080`.
2. Habiliten **HTTPS** y **MagicDNS** en el panel web de Tailscale, y obtengan el dominio automático asignado a esa laptop (ejemplo: `laptop-b.tailXXXX.ts.net`).
3. Configuren **Caddy** en la laptop del Alumno B para exponer el servicio con certificado válido automático:
   ```caddyfile
   laptop-b.tailXXXX.ts.net {
       reverse_proxy localhost:8080
   }
   ```
4. Inicien Caddy. *(Nota: Tailscale y Caddy gestionarán automáticamente un certificado público válido de Let's Encrypt).*

### Paso 3: Validación remota (Alumno A)
1. Desde la laptop del **Alumno A** (conectada a los datos de su propio celular), abran el navegador e ingresen a `https://laptop-b.tailXXXX.ts.net`.
2. **Criterio de éxito:** La aplicación del Alumno B carga con certificado HTTPS válido sin necesidad de instalar certificados manuales (`root.crt`), sin abrir puertos en ningún router y sin configurar servidores DNS locales.

### Paso 4: Desafío Final (Acceso Simultáneo)
* Manteniendo el servicio del Alumno B encendido, el **Alumno A** debe levantar su propio Caddy usando su dominio de Tailscale (`laptop-a.tailXXXX.ts.net`).
* Ambos alumnos deberán acceder simultáneamente al servicio web del otro.

---

## Preguntas de Cierre y Análisis
1. **Certificados:** ¿Por qué en la Etapa 1 fue necesario instalar manualmente el archivo `root.crt` en la computadora cliente y en la Etapa 2 no?
2. **Escalabilidad:** ¿Qué ventaja operativa ofrece configurar el servidor DNS en el DHCP del router frente a editar el archivo `/etc/hosts` en cada computadora de una empresa?
3. **Persistencia:** ¿Por qué fallaría la configuración inicial de la Etapa 1 (Pasos 1 al 4) tras un corte de luz si no se aplica el Paso 5, y qué diferencia técnica hay entre la Reserva DHCP y la IP estática manual?
4. **Conectividad:** ¿Cómo logra Tailscale conectar ambas laptops en la Etapa 2 si las redes de telefonía móvil utilizan CGNAT y bloquean las conexiones entrantes?
