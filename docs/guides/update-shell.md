El comando correcto para probarlo en tu terminal actual es:
bash
export PATH="$HOME/.opencode/bin:$PATH"
Usa el código con precaución.

Para que quede guardado de forma permanente

Si cerrás la terminal, ese export se pierde. Para dejarlo fijo en tu usuario de Debian (asumiendo que usás Bash), agregalo al final de tu ~/.bashrc:
bash
echo 'export PATH="$HOME/.opencode/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc


¿Querés revisar la salida de ls -la ~/.opencode/bin para confirmar cómo están enlazados ambos archivos, o verificar que which opencode ya apunte a la ruta correcta?
