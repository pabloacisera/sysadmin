# Guía Completa de `ssh-keygen`: Qué es, cómo funciona y paso a paso

## 1. ¿Qué es y para qué sirve `ssh-keygen`?
**`ssh-keygen`** es una herramienta de línea de comandos incluida en el paquete OpenSSH (disponible en Linux, macOS y Windows) que sirve para **crear, gestionar y convertir claves de autenticación** para el protocolo SSH (Secure Shell).

Su objetivo principal es permitirte iniciar sesión en servidores remotos o servicios (como GitHub, GitLab, AWS, etc.) **sin tener que escribir una contraseña** cada vez, ofreciendo además un nivel de seguridad mucho más alto contra ataques de fuerza bruta.

---

## 2. ¿Quién genera la clave: el cliente o el servidor?
**La clave siempre la genera el CLIENTE** (tu computadora local, desde donde te vas a conectar).

El proceso se basa en **criptografía asimétrica** y genera dos archivos vinculados matemáticamente en tu equipo (`~/.ssh/`):
1. **Clave Privada (`id_ed25519` o `id_rsa`):** Se queda **únicamente en tu computadora (el cliente)**. Es como la llave física de tu casa; nunca debes compartirla ni subirla a internet.
2. **Clave Pública (`id_ed25519.pub` o `id_rsa.pub`):** Es la que copias y entregas al **servidor** (o plataforma como GitHub). Es como la cerradura que instalas en la puerta.

> **Resumen del flujo:** El **cliente** crea ambas llaves → El **cliente** guarda la privada → El **cliente** envía la pública al **servidor**.

---

## 3. ¿En qué directorio del servidor se guardan las claves públicas?
En el servidor, las claves públicas de los clientes se almacenan dentro de un archivo de texto plano llamado **`authorized_keys`**, ubicado en la carpeta oculta `.ssh` dentro del directorio personal (*home*) del usuario con el que te vas a conectar:

* **Usuario estándar (Linux/macOS):** `/home/nombre_usuario/.ssh/authorized_keys` (o `~/.ssh/authorized_keys`)
* **Usuario `root`:** `/root/.ssh/authorized_keys`
* **Windows Server (OpenSSH):** `C:\Users\nombre_usuario\.ssh\authorized_keys` *(o `C:\ProgramData\ssh\administrators_authorized_keys` si el usuario pertenece al grupo de administradores)*

### Características de `authorized_keys`:
* **Múltiples clientes en un solo archivo:** Se guarda **una clave pública por línea**. Si varios equipos o desarrolladores necesitan acceder con el mismo usuario, basta con pegar cada clave pública una debajo de la otra.
* **Configuración personalizada:** Esta es la ruta estándar por defecto en OpenSSH, aunque puede modificarse en la configuración del servidor (`/etc/ssh/sshd_config`) mediante la directiva `AuthorizedKeysFile`.

---

## 4. ¿Cómo funciona la autenticación? (Paso a paso interno)
Cuando intentas conectarte al servidor usando tus claves, ocurre lo siguiente en milisegundos:

1. **Solicitud:** Tu computadora (cliente) le dice al servidor: *"Hola, quiero conectarme usando esta clave pública"*.
2. **Desafío:** El servidor busca esa clave pública en `~/.ssh/authorized_keys`. Si la encuentra, genera un mensaje aleatorio, lo cifra usando tu **clave pública** y te lo envía.
3. **Respuesta:** Tu computadora recibe ese mensaje cifrado y usa tu **clave privada** (la única capaz de abrirlo) para descifrarlo y devolverle una prueba al servidor.
4. **Acceso:** El servidor verifica la respuesta y te deja entrar sin pedirte contraseña.

---

## 5. Guía práctica paso a paso

### Paso 1: Generar el par de claves (en tu PC / Cliente)
Abre tu terminal (Bash, Zsh, PowerShell o CMD) y ejecuta el siguiente comando. Se recomienda el algoritmo **Ed25519** por ser más rápido y seguro que el antiguo RSA:

```bash
ssh-keygen -t ed25519 -C "tu_correo@ejemplo.com"
```
* `-t ed25519`: Especifica el tipo de algoritmo criptográfico.
* `-C "..."`: Agrega un comentario al final de la clave pública para identificar a quién pertenece.

### Paso 2: Elegir la ubicación y contraseña (Passphrase)
La terminal te hará dos preguntas:

1. **¿Dónde guardar la clave?**
   ```text
   Enter file in which to save the key (/home/usuario/.ssh/id_ed25519):
   ```
   Presiona **Enter** para aceptar la ruta por defecto.

2. **¿Agregar una frase de contraseña (Passphrase)?**
   ```text
   Enter passphrase (empty for no passphrase):
   ```
   * **Con passphrase:** Agrega una capa extra de seguridad. Si alguien roba tu clave privada, no podrá usarla sin esta contraseña.
   * **Sin passphrase (presionar Enter):** Te conectarás de forma totalmente automática (ideal para scripts o automatizaciones).

Al finalizar, verás un dibujo aleatorio (*randomart*) confirmando que tus archivos `id_ed25519` (privada) e `id_ed25519.pub` (pública) fueron creados en `~/.ssh/`.

### Paso 3: Copiar la clave pública al Servidor
Ahora debes llevar el contenido del archivo `.pub` al archivo `~/.ssh/authorized_keys` del servidor.

* **Opción A: Automática (Linux / macOS)**
  Usa este comando reemplazando `usuario` e `ip_del_servidor`:
  ```bash
  ssh-copy-id usuario@ip_del_servidor
  ```
  Te pedirá la contraseña del servidor una última vez, creará los directorios si no existen y añadirá tu clave pública con los permisos correctos.

* **Opción B: Manual (Windows, servidores sin `ssh-copy-id` o plataformas como GitHub/AWS)**
  1. Muestra el contenido de tu clave pública en pantalla:
     ```bash
     cat ~/.ssh/id_ed25519.pub
     ```
  2. Copia todo el texto que empieza con `ssh-ed25519 AAAA...`.
  3. **Si es GitHub/GitLab:** Ve a *Settings > SSH and GPG keys > New SSH key* y pega el texto.
  4. **Si es un servidor Linux:** Conéctate por SSH con contraseña y ejecuta este comando para crear la carpeta, guardar la clave y aplicar los permisos obligatorios en un solo paso:
     ```bash
     mkdir -p ~/.ssh && chmod 700 ~/.ssh && echo "PEGA_AQUI_TU_CLAVE_PUBLICA" >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys
     ```

### Paso 4: Probar la conexión
Intenta conectarte nuevamente al servidor:

```bash
ssh usuario@ip_del_servidor
```
Si todo salió bien, entrarás directamente a la terminal del servidor sin que te pida la contraseña del usuario (solo te pedirá la *passphrase* si configuraste una en el Paso 2).

---

## 6. Buenas prácticas de seguridad
* **Permisos estrictos (Cliente y Servidor):** SSH ignorará tus claves por seguridad si otros usuarios del sistema pueden leerlas o modificarlas:
  * **En el cliente:**
    ```bash
    chmod 700 ~/.ssh
    chmod 600 ~/.ssh/id_ed25519
    ```
  * **En el servidor:**
    ```bash
    chmod 700 ~/.ssh
    chmod 600 ~/.ssh/authorized_keys
    ```
* **Un par de claves por dispositivo:** No copies tu clave privada de una computadora a otra. Si usas una laptop y una PC de escritorio, genera un par de claves distinto en cada una y agrega ambas claves públicas al `authorized_keys` del servidor.
* **Respaldo:** Nunca subas tu clave privada a repositorios de código ni la envíes por correo o chat.
