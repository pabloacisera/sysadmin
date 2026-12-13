# Super Grub2 Disk: Qué es, para qué sirve y cuándo NO usarlo

**Super Grub2 Disk** es una utilidad de arranque de emergencia ultra liviana que escanea todos los discos y particiones de una PC en busca de sistemas operativos o archivos de configuración de GRUB para poder iniciarlos manualmente.

---

## ✅ Para qué SÍ sirve
* **Arrancar un Linux cuyo GRUB se rompió:** Entrar al sistema operativo cuando una actualización de Windows pisó el sector de arranque o tras clonar un disco.
* **Iniciar sistemas cuando falla el menú de arranque:** Detectar kernels (`vmlinuz`) o cargadores EFI (`bootx64.efi`) ocultos en distintas particiones y bootearlos al instante.
* **Acceder al sistema para reparar el bootloader desde adentro:** Permite entrar a tu Linux instalado para luego ejecutar `grub-install` y `update-grub` de forma definitiva.
* **Arrancar instalaciones en discos externos o configuraciones complejas:** Soporta particiones Btrfs, LVM, RAID y volúmenes cifrados con LUKS.

---

## ❌ Para qué NO sirve
* **Reparar el arranque de forma permanente por sí solo:** Super Grub2 Disk **no escribe ni modifica el disco**; solo te permite arrancar el sistema una vez. Una vez adentro, tenés que reinstalar GRUB vos mismo.
* **Reparar archivos de sistema de Windows dañados:** Aunque puede lanzar el gestor de arranque de Windows (`bootmgfw.efi`), si el registro BCD de Windows está corrupto necesitarás un ISO de instalación de Windows (`bootrec`).
* **Gestionar particiones o respaldar archivos:** No incluye gestor de archivos gráfico ni herramientas de particionado.
