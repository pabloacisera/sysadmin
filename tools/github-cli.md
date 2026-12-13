## Instalar github CLI

1. Ingreamos a https://github.com/cli/cli/blob/trunk/docs/install_linux.md#debian

2. Ejecutamos:

```bash
(type -p wget >/dev/null || (sudo apt update && sudo apt install wget -y)) \
	&& sudo mkdir -p -m 755 /etc/apt/keyrings \
	&& out=$(mktemp) && wget -nv -O$out https://cli.github.com/packages/githubcli-archive-keyring.gpg \
	&& cat $out | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null \
	&& sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
	&& sudo mkdir -p -m 755 /etc/apt/sources.list.d \
	&& echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
	&& sudo apt update \
	&& sudo apt install gh -y
```

Una vez instalado: `gh auth login` y elegimos el browser como medio de autenticación y obtendremos un url y un codigo.

# Comandos útiles de GitHub CLI (`gh`)

## Repositorios (`gh repo`)

- **`gh repo list`**
  Lista los repositorios asociados a tu cuenta (o a una organización si usas `--org`).
- **`gh repo create`**
  Crea un repositorio nuevo en GitHub.
  - Modo interactivo: `gh repo create`
  - Crear y clonar directo: `gh repo create mi-proyecto --public --clone` (o `--private`)
- **`gh repo delete`**
  Elimina un repositorio de forma permanente (requiere el permiso `delete_repo`).
  - Con confirmación: `gh repo delete usuario/mi-proyecto`
  - Sin confirmación: `gh repo delete usuario/mi-proyecto --yes`
- **`gh repo clone <usuario/repo>`**
  Clona un repositorio remoto a tu máquina local (`gh repo clone usuario/repo`).
- **`gh repo view <usuario/repo>`**
  Muestra en la terminal los detalles del repositorio (descripción, visibilidad, README, etc.).
- **`gh repo fork <usuario/repo> --clone`**
  Crea un fork del repositorio en tu cuenta (sin usar `.git` al final) y lo clona localmente configurando los remotos `origin` y `upstream`.

## Pull Requests (`gh pr`)

- **`gh pr list`**
  Lista las pull requests abiertas del repositorio actual.
- **`gh pr create --fill`**
  Crea una pull request rellenando automáticamente el título y la descripción a partir de tus commits.
- **`gh pr checkout <numero>`**
  Descarga y cambia tu entorno local a la rama de una pull request específica para revisarla o probarla.
- **`gh pr merge <numero>`**
  Fusiona una pull request directamente desde la terminal.

## Issues (`gh issue`)

- **`gh issue list`**
  Muestra los issues abiertos del repositorio actual.
- **`gh issue create`**
  Inicia un asistente interactivo en la terminal para abrir un nuevo issue.

## GitHub Actions y Releases

- **`gh run list`**
  Lista las ejecuciones recientes de los workflows de GitHub Actions.
- **`gh run watch`**
  Muestra en tiempo real el progreso de una ejecución de GitHub Actions hasta que finaliza.
- **`gh release create <tag>`**
  Crea un nuevo release (por ejemplo, `gh release create v1.0.0`) y permite adjuntar archivos compilados o paquetes.

## Utilidades generales

- **`gh browse`**
  Abre en tu navegador web el repositorio actual (o un issue, PR o archivo si lo indicas).
- **`gh status`**
  Muestra un resumen rápido de tus menciones, issues asignados y pull requests pendientes de revisión.
