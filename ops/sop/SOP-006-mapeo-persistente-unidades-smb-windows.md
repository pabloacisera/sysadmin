# SOP-006: Mapeo persistente de unidades SMB en Windows (Samba sobre Tailscale)

## Metadatos
* **ID / Caso:** `SOP-006` · `samba-smb-windows` (Procedimiento estándar)
* **Alcance:** Estaciones cliente Windows que consumen recursos compartidos Samba (Linux) por IP/DNS de Tailscale
* **Anterior:** N/A
* **Siguiente:** N/A
* **Relacionados:** [Guía: Instalación y configuración de Samba](../../docs/guides/instalacion-samba.md), [Guía: Tailscale](../../docs/guides/guia-tailscale.md), [RB-006](../runbooks/RB-006-limpieza-unidades-smb-fantasma-windows.md), [INC-2026-20](../incidents/inc-2026-20-samba-unidades-fantasma-windows.md), [INC-014](../tickets/pendients/INC-014.md), [SOP-008: Mapeo persistente de unidades SMB en Linux](./SOP-008-mapeo-persistente-unidades-smb-linux.md)

---

## Propósito y alcance
* Estandarizar la conexión de unidades de red SMB en Windows contra un servidor Samba, asegurando que las **credenciales se guarden de forma persistente** y que los mapeos se reconecten tras reinicio de sesión/equipo.
* Evitar el fallo observado cuando no se guarda la contraseña: tras reiniciar el cliente, las unidades no reconectan y pueden quedar en estado inconsistente.

## Prerrequisitos
* Servidor Samba operativo y accesible (servicio `smbd` activo; ver [guía de instalación](../../docs/guides/instalacion-samba.md)).
* Conectividad de red al servidor (LAN o Tailscale). Si se usa Tailscale, el nodo debe estar autenticado y resolviendo IP/DNS MagicDNS.
* Usuario y contraseña válidos en Samba (`smbpasswd -a <usuario>` ya ejecutado en el servidor).
* Nombre/IP del servidor y nombres exactos de los recursos compartidos (`[NombreRecurso]` en `smb.conf`).
* PowerShell o CMD en la estación Windows (para `cmdkey`/`net use`).

> **Nota (limitación de Windows / error 1219):** Windows puede bloquear dos conexiones simultáneas al *mismo servidor* usando credenciales distintas. Para montar unidades con usuarios diferentes, usar una conexión por **IP** y otra por **nombre DNS/hostname** (p. ej. MagicDNS de Tailscale), como en el ejemplo.

## Procedimiento estándar

### 1. Guardar credenciales en el Administrador de credenciales de Windows
Guardar las credenciales **antes** de mapear las unidades (o al remapear) para que sobrevivan reinicios:

```powershell
# Guardar credenciales por destino (IP y/o DNS). Usar el usuario/clave reales de Samba.
cmdkey /add:<ip-tailscale-o-servidor> /user:<usuario_samba> /pass:<contraseña>
cmdkey /add:<dns-tailscale-o-hostname> /user:<usuario_samba> /pass:<contraseña>
```

Ejemplo (Tailscale + MagicDNS):
```powershell
cmdkey /add:100.x.y.z /user:<usuario_area> /pass:<CONTRASEÑA>
cmdkey /add:<host-magicdns> /user:<usuario_admin> /pass:<CONTRASEÑA>
```

Verificar credenciales almacenadas (no muestra la contraseña):
```powershell
cmdkey /list
```

### 2. Mapear las unidades de forma persistente
```powershell
# Mapear usando la misma identidad (IP/DNS) para la que se guardó la credencial
net use Y: "\\<ip-tailscale-o-servidor>\<nombre-recurso>" /persistent:yes
net use Z: "\\<dns-tailscale-o-hostname>\<nombre-recurso>" /persistent:yes
```

Ejemplo:
```powershell
net use Y: "\\100.x.y.z\<recurso_area>" /persistent:yes
net use Z: "\\<host-magicdns>\<recurso_admin>" /persistent:yes
```

### 3. (Opcional) Validar conectividad previa
Si hay dudas de red/nombre antes de mapear:
```powershell
Test-NetConnection <ip-o-dns-servidor> -Port 445
```

## Criterios de cierre / Auditoría
* `cmdkey /list` muestra entradas para el servidor (IP/DNS) usado.
* `net use` lista las unidades con estado `OK` y las letras esperadas.
* Las unidades son accesibles desde Explorador de Windows y permiten leer/escribir según permisos Samba.
* Tras cerrar sesión o reiniciar el cliente Windows, las unidades se reconectan automáticamente (o al primer acceso) sin pedir contraseña.

## Reversión (Rollback)
* Eliminar mapeos:
  ```powershell
  net use Y: /delete /y
  net use Z: /delete /y
  ```
* Eliminar credenciales guardadas:
  ```powershell
  cmdkey /delete:<ip-tailscale-o-servidor>
  cmdkey /delete:<dns-tailscale-o-hostname>
  ```
* Si una unidad queda en estado inconsistente/"fantasma" y no se puede desconectar, aplicar [RB-006](../runbooks/RB-006-limpieza-unidades-smb-fantasma-windows.md).
