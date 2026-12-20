# RB-006: Limpieza de unidades SMB fantasma en Windows (no se desconectan tras caída del servidor)

## Metadatos
- **ID:** RB-006
- **Caso / Tema:** Unidades de red SMB quedan desconectadas/"fantasma" y no se pueden eliminar tras caída/reinicio o credenciales inválidas
- **Servicio afectado:** Cliente Windows (mapeos SMB / Explorador / LanmanWorkstation) hacia servidor Samba
- **Severidad:** Baja-Media (P3 — afecta acceso a recursos compartidos en una estación)
- **Tiempo estimado:** 5-15 minutos
- **Permisos:** Usuario local; PowerShell **como Administrador** para limpieza de Registro/servicio
- **Anterior:** [INC-2026-20](../incidents/inc-2026-20-samba-unidades-fantasma-windows.md)
- **Siguiente:** [Bitácora 2026-12-20](../shift-logs/2026-12-20.md)
- **Relacionados:** [INC-014](../tickets/pendients/INC-014.md), [SOP-006](../sop/SOP-006-mapeo-persistente-unidades-smb-windows.md), [Guía: Instalación y configuración de Samba](../../docs/guides/instalacion-samba.md)

## Disparador
Al intentar desconectar una unidad de red SMB mapeada (por caída del servidor Samba/Tailscale, reinicio del cliente o cambio de credenciales) la unidad **sigue apareciendo como desconectada** en el Explorador de Windows y/o el sistema responde que la unidad no existe o no puede eliminarla. Ejemplos típicos: `net use X: /delete` no limpia el estado, error de parámetros incompatibles (`NET HELPMSG 3510`) o mapeos que reaparecen en la UI.

## Verificaciones previas
1. Identificar las letras de unidad afectadas y el servidor destino:
```powershell
net use
Get-SmbMapping
cmdkey /list
```

2. Confirmar si el servidor es accesible (si la intención es reconectar, no solo limpiar):
```powershell
Test-NetConnection <ip-o-dns-servidor> -Port 445
```

3. Verificar si el problema es solo de credenciales (causa común tras reinicio): si no hay credencial persistente para el servidor, aplicar primero [SOP-006](../sop/SOP-006-mapeo-persistente-unidades-smb-windows.md) para guardar `cmdkey` y remapear. Continuar con este runbook solo si quedan unidades "fantasma" que no se eliminan.

## Pasos de ejecución
1. **Intento suave (no destructivo):** cerrar ventanas del Explorador que apunten a la unidad y eliminar el mapeo:
```powershell
net use Y: /delete /y
net use Z: /delete /y
```
Si el comando funciona y la unidad desaparece, saltar a **Validación**.

2. **Si la unidad persiste ("fantasma"), ejecutar limpieza forzada (PowerShell como Administrador).**  
   > **Precaución:** este procedimiento elimina entradas de mapeo en el Registro del perfil de usuario y reinicia el Explorador (se cerrarán ventanas del Explorador). Ajustar las letras `Y`/`Z` y el patrón del servidor (`<ip-servidor>|<dns-servidor>`) al caso real.

```powershell
# 1. Eliminar las letras de unidad en todos los perfiles del Registro
Get-ChildItem "Registry::HKEY_USERS\*\Network" -ErrorAction SilentlyContinue | ForEach-Object {
    $base = $_.PSPath
    Remove-Item (Join-Path $base 'Y') -Recurse -Force -ErrorAction SilentlyContinue
    Remove-Item (Join-Path $base 'Z') -Recurse -Force -ErrorAction SilentlyContinue
}

# 2. Limpiar el caché de puntos de montaje asociados al servidor (ajustar patrón)
# Ejemplo: IP Tailscale + hostname/MagicDNS (escapar puntos en IPs)
$serverPattern = '100\.x\.y\.z|<host-magicdns>'
Get-ChildItem "Registry::HKEY_USERS\*\Software\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2" -ErrorAction SilentlyContinue |
    Where-Object { $_.PSChildName -match $serverPattern } |
    Remove-Item -Recurse -Force -ErrorAction SilentlyContinue

# 3. Reiniciar el servicio cliente SMB y el Explorador de Windows
Restart-Service LanmanWorkstation -Force
taskkill /f /im explorer.exe
Start-Process explorer.exe
```

3. **Si el objetivo era reconectar (no solo limpiar):** volver a guardar credenciales y mapear de forma persistente según [SOP-006](../sop/SOP-006-mapeo-persistente-unidades-smb-windows.md):
```powershell
cmdkey /add:<ip-o-dns-servidor> /user:<usuario_samba> /pass:<contraseña>
net use Y: "\\<ip-o-dns-servidor>\<recurso>" /persistent:yes
```

## Validación
1. Confirmar que no quedan mapeos rotos:
```powershell
net use
Get-SmbMapping
```
2. Verificar que el Explorador ya no muestra la unidad fantasma desconectada.
3. Si se remapeó: acceder a la ruta `\\<servidor>\<recurso>`/letra de unidad y confirmar lectura/escritura según permisos.

## Rollback
- La limpieza de claves de Registro elimina solo los mapeos apuntados (letras/patrones indicados). Para revertir el estado funcional, volver a mapear las unidades con [SOP-006](../sop/SOP-006-mapeo-persistente-unidades-smb-windows.md).
- Si `LanmanWorkstation` no reinicia correctamente, reiniciar el equipo cliente (ventana de mantenimiento) y validar de nuevo.

## Problemas conocidos
- **Credencial no persistida tras reinicio:** las unidades no reconectan y pueden quedar en estado inconsistente; causa raíz típica. Prevención: [SOP-006](../sop/SOP-006-mapeo-persistente-unidades-smb-windows.md).
- **Error 1219 (múltiples credenciales al mismo servidor):** Windows limita conexiones al mismo nombre de servidor con usuarios distintos. Usar IP para una conexión y DNS/hostname para la otra (ver guía/SOP-006).
- **Explorador queda con caché visual:** por eso el runbook reinicia `explorer.exe` además de limpiar mapeos.
- **Ajustar patrón de servidor:** `$serverPattern` es una expresión regular; escapar puntos en IPs (ej. `100\.x\.y\.z`) y agregar el hostname/DNS real usado.
