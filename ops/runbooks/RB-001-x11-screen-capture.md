# RB-001: Configurar captura de pantalla (`Impr Pant`) en Debian (X11)

## Metadatos

- **ID:** RB-001
- **Caso / Tema:** `x11-screen-capture`
- **Servicio afectado:** Entorno gráfico X11 / atajos de teclado
- **Severidad:** Baja (no afecta servicios de producción)
- **Tiempo estimado:** 10 minutos
- **Permisos requeridos:** `sudo` para instalar paquetes; usuario normal para archivos de sesión
- **Anterior:** N/A (configuración inicial de atajo gráfico en sesión X11)
- **Siguiente:** N/A (procedimiento independiente; registrar en bitácora del turno cuando se ejecute)

## Disparador

Ejecutar este runbook cuando:

- La tecla `Impr Pant` no abre ninguna herramienta de captura.
- Se instaló una sesión gráfica basada en X11 y no hay atajo configurado.
- Otro gestor de atajos entró en conflicto y la captura dejó de funcionar.

## Requisitos previos

* Usuario con privilegios `sudo` configurados.
* Sesión gráfica basada en **X11** (estándar en LXQt, XFCE, MATE, Cinnamon o sesiones híbridas con `xfwm4`/`openbox`).

## Verificaciones previas

1. Confirmar que la sesión es X11:

   ```bash
   echo $XDG_SESSION_TYPE
   ```

   Debe devolver `x11`.

2. Verificar si ya hay un `xbindkeys` en ejecución:

   ```bash
   pgrep -a xbindkeys
   ```

3. Comprobar si los paquetes ya están instalados:

   ```bash
   dpkg -l | grep -E 'gnome-screenshot|xbindkeys'
   ```

## Pasos de ejecución

Copia y pega este bloque completo en la terminal para instalar los paquetes, configurar el atajo silencioso, garantizar el arranque automático en el entorno gráfico y activarlo en el momento:

```bash
# 1. Instalar herramientas de captura y gestor de teclas independiente
sudo apt update && sudo apt install -y gnome-screenshot xbindkeys

# 2. Definir el atajo silencioso para la tecla Impr Pant (evita mensajes en terminal)
cat << 'EOF' > ~/.xbindkeysrc
"gnome-screenshot --interactive >/dev/null 2>&1"
  Print
EOF

# 3. Asegurar inicio automático gráfico (estándar XDG Autostart)
mkdir -p ~/.config/autostart
cat << 'EOF' > ~/.config/autostart/xbindkeys.desktop
[Desktop Entry]
Type=Application
Name=xbindkeys
Exec=xbindkeys
Terminal=false
EOF

# 4. Iniciar el servicio inmediatamente en la sesión actual
killall xbindkeys 2>/dev/null; xbindkeys >/dev/null 2>&1 &
```

## Validación

1. Presiona la tecla **Impr Pant** (`Print`) sin necesidad de reiniciar.
2. Debe abrirse inmediatamente la ventana modal de **Capturar pantalla** con las opciones de *Capturar toda la pantalla*, *Capturar la ventana actual* y *Seleccionar un área*.
3. Si tienes una aplicación de terminal abierta (como `fresh`, `vim` o `htop`), no debe imprimirse ningún mensaje de advertencia sobre ella.

## Rollback

1. Detener el gestor de atajos:

   ```bash
   killall xbindkeys
   ```

2. Eliminar los archivos creados durante la ejecución:

   ```bash
   rm -f ~/.xbindkeysrc ~/.config/autostart/xbindkeys.desktop
   ```

3. Opcional: desinstalar los paquetes instalados:

   ```bash
   sudo apt remove gnome-screenshot xbindkeys
   ```

4. Restaurar el atajo anterior desde la configuración del entorno gráfico.

## Problemas conocidos

### Caso A: En otra laptop/teclado la tecla `Impr Pant` no responde

Algunos teclados envían un código distinto a `Print` (por ejemplo, `Sys_Req` o requieren `Fn`).

1. Ejecuta en terminal:

   ```bash
   xbindkeys -k
   ```

2. Aparecerá una ventana pequeña en blanco; presiona **Impr Pant**.
3. La terminal imprimirá el nombre exacto de la tecla en la última línea (ej. `m:0x0 + c:107` / `Sys_Req`).
4. Reemplaza `Print` en `~/.xbindkeysrc` por el nombre detectado y recarga:

   ```bash
   killall xbindkeys && xbindkeys >/dev/null 2>&1 &
   ```

### Caso B: Otro gestor ya tenía tomada la tecla (`BadAccess` o conflicto)

Si el entorno de escritorio tiene un atajo previo que bloquea `Print`, usa una combinación alternativa en `~/.xbindkeysrc` (por ejemplo, `Alt + Print`):

```text
"gnome-screenshot --interactive >/dev/null 2>&1"
  Alt + Print
```
