# Manual de Git y GitHub CLI (gh)

## Parte 1: Entendiendo cómo funciona Git

Git no guarda copias completas de tus archivos cada vez que guardás. En cambio, piensa en tu proyecto como una serie de "fotos instantáneas" (snapshots) en el tiempo. Para lograr esto, maneja tres estados o áreas principales en tu computadora:

1. **Directorio de trabajo (Working Directory):** Es la carpeta donde ves y editás tus archivos normalmente.
2. **Área de preparación (Staging Area / Index):** Es un borrador o "caja" donde vas metiendo los cambios exactos que querés incluir en la próxima foto.
3. **Repositorio local (.git):** Es la base de datos oculta donde Git guarda de forma permanente las fotos (commits) que ya confirmaste.

El flujo básico siempre es: **Modificás** en el directorio -> **Preparás** en el staging -> **Confirmás** en el repositorio.

---

### Comandos fundamentales

* **Iniciar y estado:**
  * `git init`: Crea un repositorio nuevo en la carpeta actual.
  * `git status`: Muestra qué archivos fueron modificados, cuáles están en preparación y cuáles no están siendo rastreados.

* **Guardar cambios:**
  * `git add <archivo>`: Pasa un archivo específico al área de preparación.
  * `git add .`: Pasa todos los archivos modificados y nuevos al área de preparación.
  * `git commit -m "Mensaje descriptivo"`: Guarda una foto permanente de lo que está en el área de preparación.

* **Ramas (Branches):**
  * `git branch`: Lista todas las ramas locales y marca con un `*` la actual.
  * `git branch <nombre>`: Crea una rama nueva.
  * `git switch <nombre>`: Cambia a la rama indicada (reemplaza al antiguo `git checkout`).
  * `git switch -c <nombre>`: Crea una rama nueva y te mueve a ella en un solo paso.
  * `git merge <rama>`: Trae los cambios de otra rama hacia la rama en la que estás parado.

* **Historial:**
  * `git log`: Muestra el historial completo de commits (ID, autor, fecha y mensaje).
  * `git log --oneline`: Muestra el historial resumido a una línea por commit (ID corto y mensaje).
  * `git log --oneline --graph --all`: Dibuja un gráfico en texto de cómo se dividen y unen las ramas.

---

### Inspeccionar el contenido de los commits

Para mirar adentro de un commit específico usando su ID (el código alfanumérico corto o largo que te da `git log`):

* `git show <id-commit>`: Muestra los datos del commit (autor, fecha, mensaje) y todo el código que se agregó o borró.
* `git show <id-commit> --stat`: Muestra solo la lista de archivos modificados y cuántas líneas cambiaron en cada uno, sin mostrar el código.
* `git show <id-commit> <ruta/archivo>`: Muestra los cambios de ese commit aplicados únicamente a un archivo puntual.
* `git show HEAD`: Muestra el contenido del último commit realizado en tu rama actual (podés usar `HEAD~1` para el anteúltimo, `HEAD~2` para el anterior, etc.).

---

### Entender `git diff` y sus configuraciones

El comando `git diff` sirve para comparar versiones y ver las diferencias línea por línea. Las líneas nuevas aparecen en verde con un `+` al inicio, y las eliminadas en rojo con un `-`.

**Comparaciones más útiles:**

* `git diff`: Compara tu directorio de trabajo actual contra el área de preparación (muestra cambios que todavía no agregaste con `git add`).
* `git diff --staged` (o `--cached`): Compara lo que ya pusiste en el área de preparación contra el último commit (muestra lo que está listo para guardarse).
* `git diff <id-commit-1> <id-commit-2>`: Compara las diferencias exactas entre dos momentos distintos de la historia.
* `git diff <rama-1>..<rama-2>`: Muestra qué tiene de diferente una rama respecto a la otra.

**Configuraciones y opciones para leer mejor los diffs:**

* `git diff --word-diff`: En lugar de marcar toda la línea como borrada y agregada, resalta exactamente qué palabra cambió dentro de la línea.
* `git diff -w` (o `--ignore-all-space`): Ignora cambios que sean solo espacios en blanco o tabulaciones. Muy útil cuando un editor reformatea el código automáticamente.
* `git diff --name-only`: Devuelve únicamente los nombres de los archivos que tienen diferencias.
* **Configurar por defecto:** Podés mejorar cómo Git muestra los diffs globalmente ejecutando estos comandos una sola vez:
  * `git config --global diff.colorMoved zebra`: Pinta de otro color las líneas que simplemente moviste de lugar (cortar y pegar) para diferenciarlas de código realmente nuevo.
  * `git config --global core.pager "less -R"`: Asegura que los colores se vean bien al desplazarte por diffs largos.

---

## Parte 2: Manual de GitHub CLI (`gh`)

GitHub CLI (`gh`) es la herramienta oficial para manejar tus repositorios, pull requests e issues directamente desde la terminal sin tener que abrir el navegador.

*Nota: Antes de empezar, tenés que vincular tu cuenta ejecutando `gh auth login` y siguiendo los pasos en pantalla.*

### Crear un repositorio

* **Crear un repositorio remoto desde cero:**
  * `gh repo create nombre-del-repo --public`: Crea un repositorio público en tu cuenta de GitHub.
  * `gh repo create nombre-del-repo --private`: Crea un repositorio privado.
  * `gh repo create nombre-del-repo --private --clone`: Lo crea en GitHub y automáticamente lo descarga (clona) a tu computadora.

* **Subir un proyecto local existente a GitHub:**
  * Parado dentro de tu carpeta local (que ya tiene `git init` y al menos un commit), ejecutá:
  * `gh repo create nombre-del-repo --private --source=. --remote=origin --push`
  * *(Esto crea el repo en la nube, lo conecta con tu carpeta local bajo el nombre `origin` y sube tu código).*

### Ver y explorar repositorios

* `gh repo list`: Lista tus propios repositorios en GitHub (muestra nombre, descripción, visibilidad y última actualización).
* `gh repo list --limit 50`: Amplía el límite de resultados mostrados (por defecto muestra 30).
* `gh repo view`: Muestra el archivo `README.md` y la descripción del repositorio en el que estás parado actualmente.
* `gh repo view usuario/nombre-repo`: Muestra la información de cualquier repositorio público o al que tengas acceso.
* `gh repo view --web`: Abre la página del repositorio actual directamente en tu navegador web.
* `gh repo clone usuario/nombre-repo`: Clona un repositorio a tu computadora (igual que `git clone`, pero sin necesidad de escribir toda la URL).

### Eliminar un repositorio

* **Por terminal:**
  * `gh repo delete usuario/nombre-repo`: Elimina el repositorio de forma permanente. Por seguridad, te va a pedir que escribas el nombre completo del repositorio para confirmar.
  * `gh repo delete usuario/nombre-repo --yes`: Lo elimina directamente sin pedir confirmación (usar con precaución).

* **Permiso necesario para borrar:** Por seguridad, `gh` no suele traer activado el permiso para eliminar repositorios la primera vez que iniciás sesión. Si te da un error de permisos (`HTTP 403`), ejecutá primero este comando para habilitarlo:
  * `gh auth refresh -h github.com -s delete_repo`


---
## Parte 3: Sincronización Remota, Deshacer Cambios y Pull Requests

### Sincronización con repositorios remotos

Para mantener conectado tu repositorio local con el de GitHub (generalmente llamado `origin`):

* `git remote -v`: Muestra las direcciones URL de los repositorios remotos vinculados a tu proyecto.
* `git push -u origin <rama>`: Sube tus commits locales a GitHub por primera vez en esa rama y deja vinculada la conexión para futuros envíos.
* `git push`: Sube tus nuevos commits a GitHub (una vez que ya usaste `-u` la primera vez).
* `git fetch`: Consulta en GitHub si hay cambios nuevos y descarga esa información, pero **no** modifica tus archivos locales todavía. Es seguro para revisar qué pasó antes de mezclar.
* `git pull`: Descarga los cambios nuevos desde GitHub y los fusiona automáticamente en tu rama actual (equivale a hacer `git fetch` seguido de `git merge`).

---

### Deshacer cambios y volver atrás

Dependiendo de en qué etapa esté tu error, se usa un comando distinto:

* **Descartar cambios no guardados (antes de `git add`):**
  * `git restore <archivo>`: Descarta los cambios hechos en ese archivo y lo devuelve al estado del último commit.
  * `git restore .`: Descarta todos los cambios sin confirmar en toda la carpeta.

* **Sacar archivos del área de preparación (después de `git add`):**
  * `git restore --staged <archivo>`: Quita el archivo de la "caja" de preparación, pero mantiene tus modificaciones intactas en el código.

* **Deshacer commits locales (que todavía no subiste con `git push`):**
  * `git reset --soft HEAD~1`: Borra el último commit, pero deja todos tus cambios listos en el área de preparación por si te faltó agregar algo o querés cambiar el mensaje.
  * `git reset --hard HEAD~1`: Borra el último commit y **elimina por completo** los cambios del código (usar con mucho cuidado).

* **Deshacer un commit ya publicado (después de `git push`):**
  * `git revert <id-commit>`: Crea un commit *nuevo* que hace exactamente lo opuesto al commit indicado. No borra el historial, por lo que es la forma segura de corregir errores cuando trabajás en equipo.

---

### Manejo de Pull Requests (PR) con GitHub CLI (`gh`)

Los Pull Requests sirven para proponer que los cambios de tu rama se integren a la rama principal (como `main`).

* **Crear un PR:**
  * `gh pr create`: Inicia un asistente interactivo en la terminal para elegir título, descripción y rama de destino.
  * `gh pr create --title "Agrega login" --body "Implementación básica"`: Crea el PR directamente en un solo comando.

* **Ver y revisar PRs:**
  * `gh pr list`: Muestra todos los Pull Requests abiertos en el repositorio.
  * `gh pr status`: Muestra el estado de los PRs creados por vos o asignados para que revises.
  * `gh pr view <numero-pr>`: Muestra la descripción y los comentarios de un PR específico.
  * `gh pr diff <numero-pr>`: Muestra en tu terminal todas las líneas de código que propone cambiar ese PR.

* **Probar y aprobar PRs:**
  * `gh pr checkout <numero-pr>`: Descarga la rama de ese PR a tu computadora y te cambia a ella para que puedas probar el código localmente.
  * `gh pr merge <numero-pr>`: Fusiona el Pull Request en la rama principal directamente desde la terminal.

---
## Parte 4: Guía Rápida de Resolución de Conflictos

Un conflicto ocurre cuando dos ramas modificaron exactamente la misma línea de un archivo (o una borró un archivo que la otra editó) y Git no puede decidir solo cuál versión conservar al hacer `git merge` o `git pull`.

### 1. Identificar el conflicto

Cuando ocurre un choque, la terminal te avisa con un mensaje como `CONFLICT (content): Merge conflict in <archivo>`.

* `git status`: Te muestra exactamente qué archivos están en conflicto bajo la sección `Unmerged paths`.

### 2. Entender las marcas dentro del archivo

Si abrís el archivo afectado en tu editor de código, vas a ver unas marcas especiales que Git insertó para mostrarte ambas versiones:

```text
<<<<<<< HEAD
Este es el código que tenés actualmente en tu rama local.
=======
Este es el código que viene de la rama que estás intentando traer.
>>>>>>> rama-entrante
```

* **`<<<<<<< HEAD` hasta `=======`**: Es tu versión actual (donde estás parado).
* **`=======` hasta `>>>>>>>`**: Es la versión entrante (del otro commit o rama).

### 3. Resolver el conflicto

Para arreglarlo, tenés que editar el archivo manualmente (o usando los botones de ayuda de tu editor como VS Code):

1. Elegí qué código querés dejar (el tuyo, el entrante, o una mezcla de ambos).
2. **Borrá por completo** las tres líneas de marcas (`<<<<<<<`, `=======` y `>>>>>>>`).
3. Guardá el archivo.

### 4. Finalizar la fusión

Una vez que limpiaste todos los archivos en conflicto, tenés que avisarle a Git que ya está resuelto:

1. `git add <archivo-resuelto>`: Marca el archivo como solucionado y lo pasa al área de preparación.
2. `git commit`: Guarda la fusión (Git te va a abrir un editor con un mensaje de merge ya escrito; solo tenés que guardarlo y cerrarlo, o usar `git commit --no-edit`).

### Cancelar todo si te arrepentís

Si empezaste a resolver un conflicto, te mareaste y querés volver todo exactamente a como estaba antes de intentar el merge o pull:

* `git merge --abort`: Cancela la fusión y limpia el estado del repositorio.
* `git rebase --abort`: Hace lo mismo si el conflicto ocurrió durante un `rebase` o un `git pull --rebase`.
