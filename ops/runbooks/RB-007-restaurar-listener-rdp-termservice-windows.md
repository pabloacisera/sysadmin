# RB-007: Restaurar el listener `rdp-tcp` (puerto 3389) cuando `TermService` está colgado en Windows

## Metadatos
- **ID:** RB-007
- **Caso / Tema:** Windows no crea el listener `rdp-tcp` ni escucha en TCP `3389`; servicios dependientes detenidos y certificado RDP sin clave privada
- **Servicio afectado:** Escritorio remoto de Windows (`TermService`, `SessionEnv`, `UmRdpService`) consumido desde Linux (FreeRDP) sobre Tailscale
- **Severidad:** Media (P3 — afecta el acceso remoto entrante a una estación)
- **Tiempo estimado:** 15-30 minutos (incluye reinicio)
- **Permisos:** **CMD como Administrador** en Windows
- **Anterior:** [INC-2026-24](../incidents/inc-2026-24-rdp-term-service-listener-windows.md)
- **Siguiente:** [Bitácora 2026-12-24](../shift-logs/2026-12-24.md)
- **Relacionados:** [INC-015](../tickets/pendients/INC-015.md), [Guía: Acceso remoto RDP entre Linux y Windows](../../docs/guides/acceso-remoto-rdp-linux-windows.md), [Herramienta: FreeRDP](../../tools/freerdp.md), [Guía: Tailscale](../../docs/guides/guia-tailscale.md)

## Disparador
Una conexión RDP entrante hacia Windows (por ejemplo `xfreerdp3` desde Debian) falla y `qwinsta`/`netstat` no muestran el [listener `rdp-tcp`](../../docs/glosario.md) ni el puerto `3389` en `LISTENING`, a pesar de que Tailscale, el firewall y la configuración RDP (`fEnableWinStation = 0x1`, `PortNumber = 3389`) están correctos. Sospechar de este procedimiento cuando `SessionEnv`/`UmRdpService` están `STOPPED` (código `1077`) o `TermService` figura `RUNNING` pero no responde a `net stop`.

> Los términos `TermService`, `SessionEnv`, `UmRdpService`, `TLS`, `NLA`, `certutil` y `qwinsta` están definidos en el [glosario](../../docs/glosario.md).

## Verificaciones previas
Ejecutar en **CMD como Administrador** antes de modificar nada:

```cmd
sc query TermService
sc query SessionEnv
sc query UmRdpService
sc queryex TermService
qwinsta
netstat -ano | findstr :3389
certutil -store "Remote Desktop"
```

Comprobar además que no sea un problema de red o política:
- `tailscale status` en ambos equipos y conectividad hacia la IP `100.x` / nombre MagicDNS de Windows.
- Registro `HKLM\SYSTEM\CurrentControlSet\Control\Terminal Server`: `fEnableWinStation = 0x1` y `WinStations\RDP-Tcp\PortNumber = 3389`.
- Firewall de Windows permitiendo RDP en el perfil de red utilizado.

## Pasos de ejecución
Todos los comandos se ejecutan en **CMD como Administrador**.

1. **Habilitar e iniciar los servicios dependientes:**
   ```cmd
   sc config SessionEnv start= demand
   sc config UmRdpService start= demand
   net start SessionEnv
   net start UmRdpService
   ```
   > El espacio después de `start=` es obligatorio en `sc config`.

2. **Forzar el reinicio de `TermService` si está colgado:** si `net stop TermService` no responde, tomar el PID de `sc queryex TermService` y forzar su finalización:
   ```cmd
   sc queryex TermService
   taskkill /F /PID <PID_DE_TERMSERVICE>
   net start TermService
   ```
   > **Precaución:** `TermService` comparte el proceso `svchost.exe` con otros servicios. Verificar el PID devuelto por `sc queryex` antes de matarlo. Tras liberarlo, `SessionEnv` y `UmRdpService` suelen arrancar y Windows regenera el certificado y el archivo de clave en `C:\ProgramData\Microsoft\Crypto\RSA\MachineKeys`.

3. **Eliminar el certificado roto (sin clave privada):** listar el almacén con `certutil -store "Remote Desktop"` y borrar el certificado que no tenga clave asociada (`TSSecKeySet1`):
   ```cmd
   certutil -delstore "Remote Desktop" <THUMBPRINT>
   ```

4. **Descartar bloqueo por TLS/NLA (solo diagnóstico temporal):** desactivar temporalmente la capa de seguridad y la autenticación NLA:
   ```cmd
   reg add "HKLM\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" /v SecurityLayer /t REG_DWORD /d 0 /f
   reg add "HKLM\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" /v UserAuthentication /t REG_DWORD /d 0 /f
   ```
   > **No dejar estos valores en `0`:** una vez validada la conexión, restaurar obligatoriamente el paso 6.

5. **Reinicio completo del equipo:** permite que `SessionEnv`, `UmRdpService` y `TermService` arranquen desde cero en el orden correcto y levanten el listener `rdp-tcp` en `3389`.

6. **Restaurar la configuración segura de TLS/NLA** (una vez confirmado que RDP conecta):
   ```cmd
   reg add "HKLM\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" /v SecurityLayer /t REG_DWORD /d 2 /f
   reg add "HKLM\SYSTEM\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" /v UserAuthentication /t REG_DWORD /d 1 /f
   ```
   Luego reiniciar `TermService` o el equipo para aplicar los valores, y volver a validar.

## Validación
1. Confirmar el listener y el puerto:
   ```cmd
   qwinsta
   netstat -ano | findstr :3389
   ```
   *Criterio:* `rdp-tcp` en estado `Listen` y `:3389` en `LISTENING`.
2. Confirmar que el almacén `Remote Desktop` tiene un certificado **con clave privada** (`TSSecKeySet1`):
   ```cmd
   certutil -store "Remote Desktop"
   ```
3. Probar la conexión real desde Debian con FreeRDP (ver [Guía: Acceso remoto RDP entre Linux y Windows](../../docs/guides/acceso-remoto-rdp-linux-windows.md)):
   ```bash
   xfreerdp3 /u:usuario /v:IP_TAILSCALE_WINDOWS /size:1280x800
   ```
4. Tras restaurar `SecurityLayer = 2` y `UserAuthentication = 1`, repetir la conexión y verificar que sigue funcionando con TLS/NLA activos.

## Rollback
- Si el certificado regenerado sigue sin clave privada, repetir el paso 3 y reiniciar; no usar RDP sin TLS/NLA en producción.
- Si `taskkill` sobre `svchost.exe` afectó a otro servicio del mismo proceso, reiniciar el equipo para recuperar el estado completo de servicios de Windows.
- Para revertir el diagnóstico temporal de TLS/NLA, ejecutar siempre el paso 6 (`SecurityLayer = 2`, `UserAuthentication = 1`).

## Problemas conocidos
- **`TermService` `RUNNING` pero inactivo:** `net stop` no responde; es necesario liberar el PID con `taskkill /F` y reiniciar.
- **`SessionEnv`/`UmRdpService` en `STOPPED` (1077):** no arrancan mientras `TermService` esté colgado; intentar `net start` antes de liberar `TermService` suele fallar.
- **`ERROR_FILE_NOT_FOUND` en `Remote Desktop` / falta `TSSecKeySet1`:** consecuencia del ciclo de inicio incompleto; se resuelve eliminando el certificado roto y reiniciando para que Windows lo regenere con clave privada.
- **RDP nunca expuesto directamente a Internet:** mantener el acceso dentro de Tailscale o una red privada, con TLS/NLA habilitados (ver [Rutina de operación](../../docs/modulo1/06-sistemas-operativos.md#rutina-de-operación)).
