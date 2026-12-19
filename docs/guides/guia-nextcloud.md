# Guía: Red, puertos y DNS en Nextcloud (Snap)

## Metadatos
* **Categoría:** `docs/guides/` · Servicios web / Nextcloud
* **Relacionados:** [Herramienta: Snap](../../tools/snap.md) · [Herramienta: Tailscale](../../tools/tailscale.md) · [Guía: Instalación y ejecución de Tailscale](./guia-tailscale.md)

---

Cuando Nextcloud se instala vía Snap, incluye su propio servidor web Apache encapsulado. Su configuración de red se administra combinando `snap set` y la herramienta interna `nextcloud.occ`.

## 1. Cambiar los puertos HTTP y HTTPS

Por defecto, Nextcloud ocupa los puertos `80` y `443`. Para moverlo a otros puertos y liberar el `80` para otro servidor web (como Nginx):

* **Cambiar a puertos alternativos (ej. 8080 y 8443):**
  ```bash
  sudo snap set nextcloud ports.http=8080 ports.https=8443
  ```
* **Verificar los puertos configurados actualmente:**
  ```bash
  sudo snap get nextcloud ports
  ```

## 2. Configurar IPs y dominios permitidos (`trusted_domains`)

Por seguridad, Nextcloud bloquea el acceso desde cualquier dirección IP o nombre DNS que no figure explícitamente en su lista blanca `trusted_domains`.

* **Listar las IPs y dominios autorizados actualmente:**
  ```bash
  sudo nextcloud.occ config:system:get trusted_domains
  ```

* **Agregar una nueva IP o nombre DNS:**
  *(Reemplazá `<indice>` por el siguiente número entero disponible en la lista, ej. `1`, `2`, `3`)*
  ```bash
  sudo nextcloud.occ config:system:set trusted_domains <indice> --value="qemu-ubuntu-server"
  ```

* **Eliminar una entrada de la lista:**
  ```bash
  sudo nextcloud.occ config:system:delete trusted_domains <indice>
  ```

## 3. Opciones para acceder por nombre DNS sin comprar dominio público

### Opción A: Archivo `hosts` local (en la PC cliente)
Permite inventar cualquier nombre local (ej. `nube.oficina`) apuntando a la IP privada o de Tailscale del servidor:
1. En la PC desde donde abrís el navegador, editá el archivo `hosts` como administrador:
   * **Windows:** `C:\Windows\System32\drivers\etc\hosts`
   * **Linux:** `/etc/hosts`
2. Agregá la línea con la IP de la máquina virtual y el nombre deseado:
   ```text
   100.88.176.2   nube.oficina
   ```
3. Autorizá ese nombre en Nextcloud ejecutando en el servidor:
   ```bash
   sudo nextcloud.occ config:system:set trusted_domains 2 --value="nube.oficina"
   ```

### Opción B: MagicDNS y HTTPS gratuito con Tailscale
Tailscale provee nombres DNS privados (`*.ts.net`) y certificados SSL gratuitos válidos dentro de tu red privada:
1. Generá el certificado SSL en el servidor Ubuntu:
   ```bash
   sudo tailscale cert qemu-ubuntu-server.<tu-red>.ts.net
   ```
2. Agregá ese dominio completo a `trusted_domains` en Nextcloud.
3. Activá los certificados en el Snap de Nextcloud:
   ```bash
   sudo nextcloud.enable-https custom -s /ruta/certificado.crt /ruta/clave.key
   ```

### Opción C: Nginx como Proxy Inverso en el puerto 80
Si movés Nextcloud al puerto `8080`, podés dejar **Nginx** escuchando en el puerto `80` como puerta única de entrada:
* Las peticiones hacia `http://qemu-ubuntu-server/my-web` las resuelve Nginx directamente.
* Las peticiones hacia un subdominio o ruta específica (ej. `nube.oficina`) las redirige Nginx internamente hacia `http://127.0.0.1:8080` mediante `proxy_pass`.
