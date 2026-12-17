# Guía: Instalación y ejecución de Tailscale

## Metadatos
* **Categoría:** `docs/guides/` · Redes / Acceso remoto seguro
* **Relacionados:** [Herramienta: Tailscale](../../tools/tailscale.md)

---

## Descarga e instalación

```bash
curl -fsSL https://tailscale.com/install.sh | sh
```

## Conectar el nodo a la tailnet

```bash
sudo tailscale up
```

El comando devuelve una URL para autenticar y registrar el dispositivo en la *tailnet*.

> Nota: conviene definir un nombre claro para la máquina y aprobar la conexión en el panel de administración de Tailscale.