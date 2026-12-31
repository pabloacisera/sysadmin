# Hardware de PC: componentes, firmware, diagnóstico y NIC

Esta lección explica las piezas físicas de una computadora de escritorio o portátil genérica: cómo se conectan en la placa madre, quién ejecuta las instrucciones, dónde trabaja y guarda datos el sistema, cómo arranca desde el chip de firmware y cómo se conecta a la red a través de su adaptador (NIC). La idea no es memorizar marcas, sino entender qué hace cada pieza, qué síntomas produce cuando falla y qué revisar antes de tocar nada.

## Metadatos
* **Módulo:** 1 (Fundamentos, hardware, sistemas y operación)
* **Lección:** 03 de 09
* **Relacionados:** [Glosario](../glosario.md#términos), [02 · Electrónica y electricidad](./02-electronica-y-electricidad.md), [04 · Redes físicas](./04-redes-fisicas.md), [05 · Servidores](./05-servidores.md), herramientas [Memtest86+](../../tools/memtest.md) y [SystemRescue](../../tools/system-rescue.md)

> **Navegación del módulo:** ← [02 · Electrónica y electricidad](./02-electronica-y-electricidad.md) · [Índice del módulo](./README.md) · [04 · Redes físicas](./04-redes-fisicas.md) →

## Mapa rápido de hardware

| Bloque | Qué responde | Lección |
|---|---|---|
| Placa madre, energía y buses | Cómo se conectan y alimentan los componentes | [02](./02-electronica-y-electricidad.md) y [03](./03-hardware-pc.md) |
| CPU | Quién ejecuta las instrucciones | [03](./03-hardware-pc.md) |
| RAM | Dónde trabaja el sistema en el momento | [03](./03-hardware-pc.md) |
| Almacenamiento | Dónde se guardan los datos | [03](./03-hardware-pc.md) |
| Fuente, refrigeración, gabinete, GPU | Qué hace falta para que el equipo sea estable y usable | [02](./02-electronica-y-electricidad.md) (PSU) y [03](./03-hardware-pc.md) (resto) |
| Firmware y arranque | Cómo pasa el equipo de apagado a sistema operativo | [03](./03-hardware-pc.md) |
| Puertos, periféricos y diagnóstico | Cómo conectar y cómo detectar fallas físicas | [03](./03-hardware-pc.md) |
| Servidores y rack | Qué cambia cuando el equipo debe funcionar 24/7 | [05 · Servidores](./05-servidores.md) |
| Adaptadores y artefactos de red | Cómo se conecta físicamente una red | [04 · Redes físicas](./04-redes-fisicas.md) (y NIC en [03](./03-hardware-pc.md)) |

## Placa madre (Motherboard)

La placa madre es la base física, eléctrica y de comunicación de la computadora. Interconecta el [procesador](../glosario.md#términos) (CPU), la memoria, el almacenamiento, la fuente de alimentación, los periféricos y las placas de expansión.

No es literalmente un "sistema nervioso": esa metáfora ayuda a entenderla, pero técnicamente cumple dos funciones principales:

- Distribuir energía eléctrica hacia todos los componentes.
- Transportar datos entre ellos mediante pistas, buses y protocolos.

<img src="../../statics/img/motherboard.jpeg" width="900">

### Qué es el chipset

El chipset es un conjunto de circuitos integrados soldados a la placa madre que gestiona el flujo de datos entre la CPU, la memoria, el almacenamiento y los periféricos. También determina qué procesadores, módulos de RAM, puertos y ranuras de expansión son compatibles con la placa.

En las placas modernas suele estar formado por uno o pocos chips. En plataformas Intel se lo conoce como PCH (*Platform Controller Hub*); en AMD se lo llama simplemente chipset.

El chipset no controla absolutamente todo el tráfico. La CPU tiene su propio controlador de memoria y varias líneas PCIe directas, normalmente destinadas a la GPU principal y a uno o dos SSD NVMe. El chipset se encarga sobre todo de concentrar y administrar los puertos USB, SATA, LAN, audio, ranuras PCIe adicionales y otras conexiones de expansión.

En resumen: la CPU es el procesador central; el chipset es el concentrador de periféricos y expansión. La RAM y la GPU principal suelen comunicarse directamente con la CPU.

> **Alimentación y regulación en la placa madre:** el VRM (módulo regulador de voltaje que convierte los 12 V en ~1,0–1,5 V para la CPU) y la fuente de alimentación (PSU, con sus rieles y conectores) se explican en detalle en [02 · Electrónica y electricidad](./02-electronica-y-electricidad.md#alimentación-y-vrm). Los buses y el arranque se ven a continuación en esta lección.

### Buses y PCIe

Un bus es un conjunto de líneas eléctricas y un protocolo que permite que distintos componentes intercambien datos. Puede ser paralelo, como los buses antiguos, o serie, como PCI Express.

El bus tiene dos partes:

- Una capa física: pistas de cobre, voltajes, conectores y señales eléctricas.
- Una capa lógica o de protocolo: cómo se empaquetan, direccionan y transmiten los datos.

Por eso un bus no es simplemente "software". Es una interfaz hardware con reglas de comunicación.

El chipset actúa como concentrador entre la CPU y muchos periféricos: USB, SATA, LAN, audio y ranuras PCIe adicionales. La CPU, a su vez, tiene líneas PCIe directas para los dispositivos más rápidos.

PCIe (*Peripheral Component Interconnect Express*) es un bus serie, punto a punto y con carriles independientes llamados *lanes*. Cada lane tiene pares diferenciales para transmitir y recibir.

Los dispositivos usan combinaciones como:

- x1: tarjetas de red, sonido o expansión simple.
- x4: SSD NVMe y algunas tarjetas de captura.
- x8: tarjetas de red de alta velocidad o configuraciones especiales.
- x16: tarjetas gráficas.

Una tarjeta gráfica suele usar x16, mientras que un SSD NVMe suele usar x4 aunque físicamente entre en una ranura más larga.

Cada generación de PCIe aproximadamente duplica el ancho de banda por lane respecto a la anterior. Además, PCIe es compatible hacia atrás: una tarjeta PCIe 4.0 puede funcionar en una ranura 3.0, pero limitada a la velocidad de la ranura.

Detalles prácticos para no confundirse:

- **Tamaño físico vs eléctrico:** una ranura puede ser físicamente x16 pero cableada a x4/x8 (lo define la placa). Importa para GPUs y NICs.
- **Líneas CPU vs chipset:** las de CPU son de menor latencia y más directas (GPU/NVMe principal); las del chipset comparten enlace con el resto.
- **Bifurcación:** algunas plataformas pueden dividir x16 en x8/x8 (útil para dos GPUs o adaptadores).

## Procesador (CPU)

<img src="../../statics/procesador.png" width="900">

### Qué es

El procesador, también llamado CPU (*Central Processing Unit* o unidad central de procesamiento), es el componente que interpreta y ejecuta las instrucciones de los programas. Recibe datos, realiza operaciones aritméticas y lógicas, toma decisiones y coordina el funcionamiento general del sistema.

Un microprocesador es la implementación de la CPU en uno o pocos circuitos integrados. En una computadora personal, el término "procesador" suele referirse al chip que se instala en el zócalo de la placa madre.

No es literalmente un "cerebro": no piensa ni entiende el significado de lo que hace. Ejecuta instrucciones codificadas en binario, una detrás de otra, a enorme velocidad.

### Para qué sirve

El procesador se encarga de:

- Ejecutar las instrucciones de los programas.
- Realizar cálculos enteros y de punto flotante.
- Comparar valores y tomar decisiones lógicas.
- Leer y escribir datos en memoria.
- Coordinar el flujo de información entre la memoria, los dispositivos de entrada/salida y otros componentes.
- Atender interrupciones y eventos del sistema.

En un equipo moderno, la CPU también integra el controlador de memoria, parte de la conectividad PCIe y, en muchos casos, una GPU integrada. Por eso ya no es solo un "calculador": es un sistema completo dentro de un chip.

### Cómo está construido

Un procesador moderno es un circuito integrado fabricado sobre una oblea de silicio. Dentro de su encapsulado hay un dado (*die*) con miles de millones de transistores interconectados en varias capas de metal.

A grandes rasgos, está formado por:

#### Núcleos

Un núcleo es una unidad de procesamiento individual dentro de la CPU. Cada núcleo puede ejecutar instrucciones de forma relativamente independiente.

Un procesador con 8 núcleos físicos puede atender 8 tareas en paralelo, aunque el sistema operativo reparte el trabajo entre muchos más procesos. Si tiene *Hyper-Threading* o SMT, cada núcleo físico puede presentarse como dos núcleos lógicos, pero no duplica los recursos físicos.

#### Unidad de control

La unidad de control (*Control Unit* o CU) dirige el funcionamiento del procesador. Se encarga de buscar instrucciones, decodificarlas y coordinar qué unidades deben ejecutarlas.

También administra el flujo de datos entre los registros, la memoria caché y la unidad aritmético-lógica.

#### Unidad aritmético-lógica

La ALU (*Arithmetic Logic Unit*) realiza operaciones matemáticas y lógicas: sumas, restas, comparaciones, operaciones bit a bit y otras funciones básicas.

Muchos procesadores tienen además una unidad de punto flotante (*FPU*) especializada en números decimales y operaciones científicas.

#### Registros

Los registros son pequeñas memorias internas, extremadamente rápidas, que guardan los datos con los que la CPU está trabajando en ese instante.

Son mucho más rápidos que la caché y la RAM, pero también mucho más pequeños. Guardan operandos, resultados temporales, direcciones de memoria y el estado de las instrucciones.

#### Memoria caché

La caché es una memoria pequeña y rápida que guarda datos e instrucciones de uso frecuente para evitar que la CPU tenga que ir siempre a la RAM.

Se organiza en niveles:

- L1: la más pequeña y rápida; suele estar dentro de cada núcleo.
- L2: más grande y algo más lenta; puede ser privada por núcleo o compartida.
- L3: más grande y compartida entre varios núcleos.

La caché no reemplaza a la RAM: la complementa. Guarda lo que se está usando ahora para reducir la latencia.

#### Controlador de memoria

El controlador de memoria es la parte del procesador que gestiona el acceso a la RAM. Regula las señales entrantes y salientes de los módulos de memoria y reparte el ancho de banda entre los núcleos.

En las arquitecturas modernas está integrado en la CPU, no en el chipset. Por eso la memoria se comunica directamente con el procesador.

#### Interconexión interna

Los núcleos, la caché, el controlador de memoria y los demás bloques se comunican mediante una red de interconexión interna. Puede recibir nombres como *ring bus*, *mesh* o *fabric* según el fabricante.

Esa red transporta datos y órdenes entre los distintos bloques. Su diseño influye en la latencia y en el rendimiento cuando muchos núcleos trabajan a la vez.

#### Reloj

El procesador trabaja sincronizado por una señal de reloj. La frecuencia, medida en gigahercios (GHz), indica cuántos ciclos por segundo puede realizar el circuito.

Un ciclo de reloj no equivale a una instrucción completa. Una instrucción puede necesitar varios ciclos, y un procesador moderno puede ejecutar varias instrucciones por ciclo gracias al paralelismo interno.

#### Memoria integrada y otros bloques

Además de los núcleos, el procesador puede incluir:

- GPU integrada para gráficos básicos.
- Controlador PCIe para tarjetas gráficas y SSD NVMe.
- Controlador de memoria para RAM DDR.
- Motor de cifrado y aceleradores específicos.
- Bloques de gestión de energía y sensores térmicos.

### Cómo se fabrica

El proceso de fabricación es complejo y se realiza en salas limpias:

1. Se parte de una oblea de silicio ultrapuro.
2. Se aplican capas de materiales fotosensibles y se exponen a luz ultravioleta mediante fotolitografía.
3. Se graban patrones microscópicos y se dopa el silicio para crear zonas conductoras y aislantes.
4. Se depositan capas de metal para conectar los transistores.
5. Se corta la oblea en dados y cada dado se encapsula en un chip.
6. El chip se monta en un sustrato con contactos eléctricos y se cubre con un disipador o *heat spreader*.

El tamaño de los transistores se mide en nanómetros, aunque el número comercial del proceso no equivale exactamente al tamaño físico de una parte del transistor. Es una denominación tecnológica.

### Cómo funciona

El ciclo básico de ejecución se conoce como *fetch-decode-execute*:

1. Fetch: la CPU busca la próxima instrucción en memoria.
2. Decode: la unidad de control interpreta qué operación debe realizar.
3. Execute: la ALU o la unidad correspondiente realiza la operación.
4. Write-back: el resultado se guarda en un registro o en memoria.

Los procesadores modernos no siguen este ciclo de forma estrictamente secuencial. Usan ejecución fuera de orden, ejecución especulativa, múltiples unidades de ejecución y predicción de saltos para mantener ocupadas sus unidades internas.

También tienen varios niveles de caché y un sistema de interrupciones que les permite responder a eventos externos sin detener por completo lo que estaban haciendo.

### Parámetros importantes

| Parámetro | Qué indica |
|---|---|
| Núcleos | Cantidad de unidades de procesamiento físicas |
| Hilos | Cantidad de flujos lógicos que puede atender |
| Frecuencia base | Velocidad mínima garantizada en carga sostenida |
| Frecuencia turbo | Velocidad máxima temporal en condiciones favorables |
| Caché | Memoria rápida interna disponible |
| TDP o consumo | Calor que debe disiparse y energía que requiere |
| Litografía | Tecnología de fabricación del chip |
| Zócalo | Tipo de conexión física con la placa madre |
| Canales de memoria | Cantidad de canales RAM que soporta |

### Tipos de procesador

- De escritorio: priorizan rendimiento y capacidad de refrigeración.
- De portátil: priorizan eficiencia energética y bajo consumo.
- De servidor: priorizan núcleos, memoria, confiabilidad y soporte ECC.
- De móvil o embebido: integran CPU, GPU, módem y otros bloques en un SoC.

## Memoria RAM

<img src="../../statics/memoria_ram.png" width="900">

### Qué es

La memoria RAM (*Random Access Memory* o memoria de acceso aleatorio) es una memoria temporal que el sistema operativo usa para guardar los programas y los datos que se están ejecutando en ese momento.

Es de acceso aleatorio porque se puede acceder a cualquier posición en un tiempo relativamente similar, sin tener que recorrer todo el contenido desde el principio como en una cinta.

La RAM es volátil: pierde su contenido cuando se corta la alimentación. Por eso no sirve para guardar archivos de forma permanente; para eso están el SSD, el disco duro o la memoria flash.

### Para qué sirve

La RAM funciona como el espacio de trabajo inmediato del sistema:

- Carga el sistema operativo y los programas en ejecución.
- Guarda los datos que los programas están usando.
- Permite que la CPU acceda rápidamente a instrucciones y datos.
- Actúa como intermediaria entre la caché de la CPU y el almacenamiento.
- Mantiene múltiples procesos abiertos al mismo tiempo.

Cuando falta RAM, el sistema empieza a usar el disco como memoria virtual (*swap*). Eso es mucho más lento y produce la sensación de que el equipo se arrastra.

### Cómo está construida

Un módulo de RAM es una pequeña placa de circuito impreso con varios chips de memoria soldados, contactos dorados en el borde y, en los módulos modernos, un chip SPD que guarda información sobre sus características.

Los tipos físicos más comunes son:

- DIMM: módulos largos para computadoras de escritorio.
- SO-DIMM: módulos más cortos para portátiles y equipos compactos.

#### Celda DRAM

La RAM principal usa tecnología DRAM (*Dynamic Random Access Memory*). Cada celda básica está formada por un transistor y un capacitor:

- El capacitor almacena una carga eléctrica que representa un bit.
- El transistor actúa como una compuerta que permite leer o escribir esa carga.

Si el capacitor tiene carga, se interpreta como un 1; si está descargado, como un 0. En la práctica se usan niveles de tensión y umbrales, no una carga ideal perfecta.

Como el capacitor pierde carga con el tiempo, la DRAM necesita refrescarse constantemente. Ese refresco es una de las razones por las que la DRAM es más lenta que la SRAM usada en la caché.

#### SRAM y DRAM

La SRAM (*Static RAM*) se usa en las cachés de la CPU. Está formada por varios transistores por celda, no necesita refresco y es muy rápida, pero también es cara y ocupa mucho espacio.

La DRAM usa una celda más simple y densa, por eso permite fabricar módulos de gran capacidad a bajo costo. Es más lenta que la SRAM, pero mucho más barata por gigabyte.

#### Organización interna

Cada chip de memoria se organiza en bancos, filas y columnas. Para acceder a un dato, el controlador de memoria activa una fila, lee o escribe una columna y luego cierra la fila.

Ese proceso introduce latencias que se miden en ciclos de reloj. La latencia CAS, por ejemplo, indica cuántos ciclos tarda la memoria en entregar un dato solicitado.

#### Canales

Los módulos se conectan al controlador de memoria mediante canales. Un sistema de doble canal puede acceder a dos módulos en paralelo, lo que aumenta el ancho de banda disponible.

Por eso conviene instalar la memoria en las ranuras correctas según el manual de la placa madre. Poner dos módulos en el canal equivocado puede hacer que funcionen en modo de canal único.

### Cómo funciona

Cuando un programa necesita un dato, la CPU primero busca en sus registros y en la caché. Si no lo encuentra, lo pide a la RAM. Si tampoco está allí, el sistema operativo lo carga desde el almacenamiento.

La RAM no "piensa" ni procesa: solo almacena y entrega datos. Su velocidad se mide por dos parámetros principales:

- Ancho de banda: cuántos datos puede transferir por segundo.
- Latencia: cuánto tarda en entregar un dato solicitado.

Un módulo con mayor frecuencia tiene más ancho de banda, pero puede tener latencias más altas. Por eso no siempre la frecuencia más alta es automáticamente la mejor opción.

### Tipos de DDR

| Generación | Característica general |
|---|---|
| DDR3 | Generación antigua, voltajes más altos y menor densidad |
| DDR4 | Común en equipos de escritorio y portátiles recientes |
| DDR5 | Mayor ancho de banda y subcanales internos más pequeños |

DDR significa *Double Data Rate*: transfiere datos tanto en el flanco de subida como en el de bajada de la señal de reloj. Por eso su velocidad efectiva es mayor que la frecuencia base del reloj.

Las generaciones no son compatibles físicamente entre sí. Una ranura DDR4 no acepta un módulo DDR5, y viceversa.

### Perfiles y configuración

Los módulos modernos incluyen perfiles de configuración como XMP en Intel o EXPO en AMD. Esos perfiles ajustan frecuencia, voltaje y latencias para aprovechar la velocidad nominal del módulo.

Si no se activan, la memoria puede funcionar a una velocidad base más conservadora. Activarlos no garantiza que el sistema sea estable: depende del controlador de memoria, la placa madre y la calidad de los módulos.

### ECC y memoria de servidor

ECC (*Error Correcting Code*) es memoria que puede detectar y corregir ciertos errores de un bit. Es importante en servidores porque un bit corrupto puede romper datos, servicios o máquinas virtuales sin avisar.

Tipos que conviene reconocer:

- **UDIMM:** sin buffer/registro (común en PC).
- **RDIMM (Registered):** tiene registro; reduce carga eléctrica sobre el controlador de memoria y permite más capacidad (común en servidores).
- **LRDIMM:** usa buffer para grandes capacidades (servidores de alta densidad).

No todas las CPUs/placas soportan ECC ni todos los tipos. Es una decisión de plataforma, no solo de "comprar otro módulo".

### Memoria no es almacenamiento

Es común confundir RAM con almacenamiento. No son lo mismo:

| Aspecto | RAM | Almacenamiento |
|---|---|---|
| Persistencia | Volátil: pierde datos sin energía | No volátil: conserva datos |
| Velocidad | Muy rápida | Más lenta |
| Función | Espacio de trabajo temporal | Guardar archivos y programas |
| Ejemplos | DDR4, DDR5 | SSD, HDD, pendrive |

La RAM guarda lo que se está usando ahora; el almacenamiento guarda lo que debe conservarse aunque el equipo se apague.

## Almacenamiento

El almacenamiento guarda datos de forma persistente: sistema operativo, programas, configuraciones y archivos. A diferencia de la RAM, no pierde el contenido al apagar el equipo.

### HDD (disco duro mecánico)

Guarda los datos en platos magnéticos que giran. Un brazo con cabezales de lectura/escritura se mueve sobre ellos para leer o grabar. Es barato por gigabyte, pero lento y sensible a golpes.

<img src="../../statics/hdd.png" width="900">

Puntos clave para un SysAdmin:

- **Partes móviles:** un golpe o vibración puede dañar platos/cabezales.
- **Latencia mecánica:** el brazo debe posicionarse; por eso es mucho más lento que un SSD en accesos aleatorios.
- **Uso actual:** backups, almacenamiento masivo barato, archivado. Cada vez menos como disco de sistema.

### SSD (unidad de estado sólido)

Guarda los datos en chips de memoria flash NAND, sin partes móviles. Un controlador administra el acceso. Es mucho más rápido y silencioso que un HDD.

<img src="../../statics/ssd.png" width="900">

Puntos clave:

- **Sin partes móviles:** mejor resistencia a golpes y menor latencia.
- **Controlador:** decide dónde se escriben los datos, hace wear leveling, garbage collection y corrección de errores.
- **Desgaste:** la flash NAND tiene ciclos de escritura limitados (se mide en TBW/DWPD). Para escritorio suele sobrar; para servidor hay que dimensionarlo.

### Interfaces y protocolos (no son lo mismo)

Es común confundir la forma física con el protocolo.

| Interfaz/formato | Protocolo típico | Comentario |
|---|---|---|
| SATA 2,5" | SATA/AHCI | SSD o HDD, hasta ~600 MB/s teóricos (SATA III) |
| SATA 3,5" | SATA/AHCI | HDD de escritorio/servidor |
| M.2 (ranura) | NVMe (PCIe) o SATA | Mismo conector físico posible, protocolo distinto |
| U.2 / U.3 | NVMe (PCIe) | Común en servidores (2,5" con conector distinto) |
| PCIe add-in card (AIC) | NVMe (PCIe) | SSD en tarjeta PCIe |

- **SATA** es una interfaz pensada originalmente para discos mecánicos; AHCI es el modo/protocolo clásico.
- **NVMe** es un protocolo diseñado para flash sobre PCIe: mucha menor latencia y más paralelismo (colas/comandos).
- **M.2** es un formato físico. Puede ser M.2 SATA o M.2 NVMe; no son intercambiables aunque encajen (depende de la placa y la muesca/key).

### M.2: tamaños y llaves

- Tamaños comunes: 2280 (22 mm de ancho, 80 mm de largo), también 2230/2242/2260/22110.
- Llaves (muescas): **M-key** (NVMe x4 típico), **B-key**, **B+M** (a menudo SATA o x2). La llave evita conectar lo incompatible.

### Características importantes de un SSD

- **Tipo de NAND:** SLC/MLC/TLC/QLC (de más duradera/cara a más densa/barata). Para servidor se prefiere mayor resistencia.
- **DRAM cache:** algunos SSD tienen DRAM para la tabla de mapeo; los DRAM-less usan HMB o son más lentos en cargas pesadas.
- **TBW/DWPD:** terabytes escritos / escrituras por día durante la garantía. Sirve para estimar vida útil.
- **SMART:** datos de autodiagnóstico del disco (errores, temperatura, sectores reasignados, desgaste). Revisarlo es básico en operación.

### Qué mirar como SysAdmin

- Confirmar si un M.2 es SATA o NVMe antes de comprar/reemplazar.
- No llenar SSD al 100%: necesita espacio libre para rendimiento y vida útil.
- Monitorear SMART y temperatura.
- Para servidores, usar discos con firmware y resistencia adecuados al workload (no todo SSD de consumo sirve para escrituras intensivas 24/7).

> Para interfaces y formatos específicos de servidor (SAS, U.2/U.3, backplane y bahías *hot-swap*), ver [Almacenamiento en servidor](./05-servidores.md#almacenamiento-en-servidor).

## GPU (tarjeta gráfica)

La GPU (*Graphics Processing Unit*) es un procesador especializado en operaciones paralelas. Su uso clásico es generar gráficos, pero también se usa para cómputo (IA, render, transcodificación).

### Integrada vs dedicada

| Tipo | Dónde está | Cuándo alcanza |
|---|---|---|
| Integrada (iGPU) | Dentro de la CPU o del SoC | Escritorio, oficina, servidor sin video pesado, consola/diagnóstico |
| Dedicada (dGPU) | Tarjeta PCIe propia | Juegos, 3D, CAD, IA, virtualización con passthrough, múltiples salidas |

### Componentes y conceptos

- **VRAM:** memoria propia de la GPU para texturas/framebuffers/datos. No es la RAM del sistema.
- **Interfaz:** normalmente PCIe x16 (ver sección PCIe). Puede consumir energía extra por conectores 6+2/8 pines.
- **Salidas de video:** HDMI, DisplayPort, DVI, VGA (legado).
- **Drivers:** la GPU necesita [driver](../glosario.md#términos) correcto; en Linux puede cambiar mucho el comportamiento (nouveau/nvidia, amdgpu, intel).
- **GPGPU:** uso de la GPU para cálculo general (CUDA/ROCm/OpenCL).

### Para SysAdmin

- Un servidor suele no necesitar GPU dedicada; la integrada o video básico por BMC alcanza para administración.
- Si hay GPU dedicada, revisar compatibilidad física (largo, slots), alimentación y refrigeración.
- En virtualización, "GPU passthrough" entrega una GPU a una VM; requiere soporte de plataforma (IOMMU/VT-d/AMD-Vi).

## Refrigeración y manejo térmico

Los componentes electrónicos transforman parte de la energía en calor. Si el calor no se extrae, sube la temperatura, baja el rendimiento (*thermal throttling*) y puede haber apagados o daño.

### Piezas y mecanismos

- **Disipador (heatsink):** bloque de metal (aluminio/cobre) que aumenta la superficie de intercambio.
- **Pasta térmica:** rellena microimperfecciones entre el chip/IHS y el disipador para mejorar la transferencia. Se degrada con el tiempo.
- **Heatspreader/IHS:** tapa metálica sobre el chip (CPU) que reparte calor hacia el disipador.
- **Ventilador:** mueve aire. Tamaños comunes 80/120/140 mm; en servidores, ventiladores de alta presión en formato chico.
- **Refrigeración líquida (AIO/custom):** traslada calor a un radiador con líquido; útil en cargas altas, pero agrega puntos de falla (bomba, fugas).

### Flujo de aire

- Lo habitual: aire frío entra por frente/abajo y sale caliente por atrás/arriba.
- **Presión positiva:** entra más aire del que sale (ayuda a reducir polvo con filtros).
- **Presión negativa:** sale más de lo que entra (mete polvo por rendijas).
- Evitar recircular aire caliente (cables desordenados, tapas abiertas mal usadas, polvo en filtros).

### Qué monitorear

- Temperatura CPU/GPU/discos/controladora.
- RPM de ventiladores.
- Eventos de throttling o apagado térmico.
- Polvo acumulado (mantenimiento preventivo).

**Criterio de SysAdmin:** "se apaga solo" o "baja rendimiento después de un rato" suele ser térmico, polvo, pasta, ventilador detenido o mala ventilación del rack/gabinete.

## Gabinete y form factors

El gabinete (chasis/case) sostiene y protege los componentes, organiza el flujo de aire y expone los puertos frontales.

### Form factors de placa madre

| Form factor | Tamaño aproximado | Uso típico |
|---|---|---|
| ATX | 305 × 244 mm | Escritorio/torre estándar, más ranuras |
| Micro-ATX (mATX) | 244 × 244 mm | Escritorio compacto |
| Mini-ITX | 170 × 170 mm | Equipos pequeños, pocas ranuras |
| E-ATX / SSI-EEB | más grande | Workstation/servidor (según plataforma) |

El gabinete, la placa madre y la fuente deben ser compatibles en formato.

### Partes a reconocer

- **Bahías:** 3,5" (HDD), 2,5" (SSD), 5,25" (legacy/ópticas).
- **Standoffs:** separadores que evitan que la placa madre haga cortocircuito contra el chasis.
- **Panel frontal:** botones power/reset, LEDs, USB/audio frontal (se conectan a headers de la placa).
- **Slots de expansión traseros:** para PCIe (GPU, NIC, HBA).
- **Filtros de polvo y gestión de cables:** afectan temperatura y mantenimiento.

## Proceso de arranque

El arranque combina hardware, firmware y software. Conviene separarlos para entender qué hace cada parte.

### 1. Etapa eléctrica

Cuando encendés el equipo, la fuente de alimentación entrega corriente continua en sus distintos rieles: 12 V, 5 V, 3,3 V, -12 V y 5 VSB.

Los VRM de la placa madre reducen y estabilizan ese voltaje. El VRM del CPU convierte los 12 V en menos de 1,5 V, y los VRM de la memoria y del chipset hacen lo propio con sus tensiones correspondientes.

### 2. Etapa de firmware

El chip de firmware UEFI/BIOS ejecuta el POST (*Power-On Self-Test* o autoprueba de arranque). Inicializa el hardware básico, detecta la memoria, verifica la CPU y prepara los dispositivos necesarios para arrancar.

El UEFI/BIOS es firmware: un programa grabado en una memoria flash dentro de la placa madre. No es electricidad ni software del sistema operativo.

### 3. Etapa de software

Después del POST, el firmware cede el control al gestor de arranque del disco. Ese gestor carga el sistema operativo, que ya pertenece a la capa de software.

A partir de ahí, las pistas de cobre transportan pulsos eléctricos diferenciales siguiendo buses de alta velocidad como PCIe y los canales dedicados a la RAM.

## Capas que conviene no mezclar

| Capa | Qué estudia | Ejemplos |
|---|---|---|
| Eléctrica/electrónica | Voltaje, corriente y componentes físicos | VRM, MOSFET, bobina, capacitor, pistas de cobre |
| Digital/arquitectura | Cómo se comunican los chips | Chipset, buses, PCIe, lanes, RAM |
| Firmware | Programa básico grabado en un chip | UEFI/BIOS, POST |
| Software | Programas del sistema operativo | Gestor de arranque, Windows, Linux |

El bus y PCIe no son software: son una interfaz física con pistas, voltajes y señales diferenciales, más un protocolo lógico que define cómo se transmiten los datos. El firmware UEFI sí es software grabado en un chip, y el gestor de arranque ya pertenece al mundo del software.

## Firmware (UEFI/BIOS) y arranque

El firmware es software grabado en un chip de la placa madre. Inicializa el hardware y entrega el control al sistema operativo.

### BIOS vs UEFI

- **BIOS (legacy):** interfaz antigua, arranque MBR, limitaciones históricas.
- **UEFI:** reemplazo moderno. Soporta discos grandes (GPT), interfaz más rica, Secure Boot, drivers de arranque, red/preboot en algunos equipos.

### Qué hace el firmware

- POST: verifica CPU, RAM, GPU/video, dispositivos básicos.
- Inicializa controladores y buses.
- Aplica configuración guardada (orden de arranque, perfiles de memoria, virtualización).
- Carga el bootloader desde el disco/USB/red.

### Configuraciones que un SysAdmin toca seguido

- **Boot order:** desde qué disco/USB/red arrancar.
- **Secure Boot:** permite arrancar solo binarios firmados (puede bloquear instaladores o drivers no firmados).
- **XMP/EXPO:** perfil de velocidad de RAM.
- **Virtualización:** Intel VT-x/AMD-V, VT-d/IOMMU (necesario para hipervisores/passthrough).
- **Contraseña de firmware y boot:** control físico básico.
- **Fecha/hora:** depende del RTC.

### CMOS/RTC y batería

La configuración y el reloj en tiempo real se mantienen con energía. La batería típica es una CR2032 tipo moneda. Síntomas de batería agotada: hora/reset de fecha, pérdida de configuración, errores de arranque.

### Actualizar firmware

Actualizar BIOS/UEFI puede corregir compatibilidad (CPU/RAM) o bugs, pero es una operación de riesgo: un corte de energía a mitad puede dejar la placa inutilizable. Hacerlo solo con motivo, con energía estable y siguiendo el procedimiento del fabricante.

### Buses de arranque y particionado (lo mínimo)

- **MBR/Legacy:** esquema viejo, ligado a BIOS.
- **GPT/UEFI:** esquema moderno, múltiples particiones, requerido por flujos UEFI comunes.
- **Bootloader:** programa que carga el SO (ej. GRUB en Linux, Windows Boot Manager).

## Periféricos, puertos y conectores

Un SysAdmin conecta, diagnostica y a veces improvisa reemplazos. Reconocer puertos físicos ahorra tiempo.

### USB

| Tipo | Notas |
|---|---|
| USB-A | El rectangular clásico |
| USB-B / Mini / Micro | Impresoras, dispositivos viejos |
| USB-C | Reversible; puede llevar datos, video (DP Alt Mode) y energía (PD), depende del puerto |
| USB 2.0 / 3.x / USB4 | Distintas velocidades; el color/etiqueta ayuda pero no garantiza |

USB transporta datos y, según el caso, energía. "USB-C" describe la forma, no la velocidad ni las capacidades.

### Video

- **HDMI:** común en monitores/TV.
- **DisplayPort (DP):** común en PC; buena soporte de monitores de alta tasa.
- **VGA:** analógico, legado.
- **DVI:** legado digital/analógico según variante.

### Almacenamiento y expansión externos

- **SATA / eSATA:** discos.
- **SAS:** en servidores (ver sección servidores).
- **Thunderbolt (usa USB-C):** túnel PCIe/DP de alta velocidad (según versión).

### Audio y otros

- **Jack 3,5 mm:** analógico.
- **S/PDIF óptico/coaxial:** audio digital.
- **Puerto serie (COM/RS-232):** legado pero muy vivo en consola de equipos de red/servidores.
- **PS/2:** teclado/mouse legado.

## Diagnóstico físico básico

Antes de reemplazar piezas, revisar lo obvio:

1. **Energía:** cable, toma, llave de la PSU, tester de fuente, conectores 24-pin/EPS bien asentados.
2. **POST:** ¿hay imagen/beeps/LEDs de diagnóstico? Códigos/LEDs en placa madre dan pista (CPU/RAM/VGA/boot).
3. **Mínimo arrancable:** CPU, 1 módulo de RAM, fuente, placa; sacar lo no esencial.
4. **RAM:** reseat (quitar y volver a asentar), probar módulo por módulo/ranura por ranura.
5. **Térmica:** ventiladores giran, disipador bien montado, pasta, polvo.
6. **Almacenamiento:** ¿lo detecta UEFI? ¿SMART sano?
7. **Arranque:** orden de boot, disco correcto, Secure Boot.
8. **Registro:** tomar nota de cambios y síntomas (sirve para runbook/incidente).

Herramientas útiles del repo: [Memtest86+](../../tools/memtest.md) (RAM), [SystemRescue](../../tools/system-rescue.md) (rescate), [ShredOS](../../tools/shredos.md) (borrado seguro), [Super Grub2 Disk](../../tools/supergrub.md) (arranque).

> **Antes de abrir el gabinete o manipular piezas:** repasá siempre [Seguridad eléctrica y ESD](./02-electronica-y-electricidad.md#seguridad-eléctrica-y-esd). Para fallas de red que no son de placa/energía, seguí el [Diagnóstico rápido de red física](./04-redes-fisicas.md#diagnóstico-rápido-de-red-física).

## Adaptador de red (NIC: Ethernet y Wi-Fi)

Una NIC (*Network Interface Card*, adaptador/tarjeta de red) es el componente que conecta un equipo a una red. Puede venir integrada en la placa madre (onboard) o como tarjeta PCIe/USB. También existe como adaptador externo por puerto USB. Más precisamente, funciona como un **traductor físico y lógico**: por un lado entiende los datos digitales (bits y paquetes) que maneja el sistema operativo, y por otro los convierte al formato físico del medio por el que viajan: señales eléctricas en **cobre**, pulsos de luz en **fibra óptica** u ondas electromagnéticas en el **aire (Wi-Fi)** (términos relacionados en el [Glosario](../glosario.md#términos)).

### De qué está hecha (componentes principales)

Por dentro, una NIC combina hardware de procesamiento lógico y hardware de señal física:

- **Chip controlador de red (chipset dedicado de la NIC):** es el "cerebro" del adaptador. Gestiona el envío y la recepción de datos, coordina el acceso al bus (PCIe o USB) y alivia al procesador principal del trabajo repetitivo de mover y encapsular tráfico. Integra lógica de control de acceso al medio (controlador MAC).
- **Búfer de memoria:** memoria interna (RAM/ FIFO) que funciona como cola de espera temporal. Almacena tramas entrantes o salientes cuando llegan más rápido de lo que el sistema o el medio pueden procesar en ese instante, evitando pérdidas por picos breves de tráfico.
- **Transceptor PHY (*Physical Layer transceiver*):** el traductor de la capa física. Convierte los bits digitales del controlador en señales analógicas del medio (voltajes, luz u ondas de radio) al transmitir, y hace el camino inverso al recibir.
- **Interfaz hacia el medio físico (según el tipo de red):**
  - **Puerto RJ-45 con transformador magnético de aislamiento (*magnetics*):** en Ethernet sobre par trenzado de cobre. El transformador (junto con filtros) aísla galvánicamente la electrónica de la placa respecto del cable de red, protege contra sobretensiones y picos eléctricos externos, y acopla correctamente la señal diferencial al par de cobre.
  - **Módulo de radiofrecuencia (RF) con antenas:** en adaptadores Wi-Fi. Incluye el transceptor de radio que trabaja en las bandas inalámbricas y una o varias antenas para irradiar y captar las ondas electromagnéticas.
  - **Puerto SFP/SFP+ o transceptor óptico integrado:** en NICs de fibra o de alta velocidad para rack. Aquí la conversión eléctrico↔luz la realiza el módulo óptico (transceiver) que se inserta en la ranura SFP/SFP+, por lo que la señal ya viaja como pulsos de luz hacia la fibra (ver [Fibra óptica](./04-redes-fisicas.md#fibra-óptica) y [DAC y AOC](./04-redes-fisicas.md#dac-y-aoc)).

### Cómo funciona paso a paso

Para entender qué hace la NIC, seguimos el recorrido de un dato en ambos sentidos.

#### 1. Envío de datos (de la RAM al cable, la fibra o el aire)

1. **Entrega desde el sistema operativo:** cuando una aplicación envía información, el SO arma un paquete de red (por ejemplo, un paquete IP) en memoria y se lo entrega al *driver* (controlador de software) de la NIC.
2. **Encapsulamiento en trama (controlador MAC — Capa de Enlace / L2):** el controlador MAC de la NIC toma ese paquete y lo encapsula en una **trama** (la unidad de datos que viaja dentro de una red local). Para eso le agrega una cabecera con, entre otros campos:
   - la **dirección MAC de origen** (identificador físico de esta NIC) y la **dirección MAC de destino** (a qué equipo o interfaz de la red local va dirigida la trama);
   - un campo que indica qué tipo de protocolo lleva dentro (*EtherType*, para que el receptor sepa qué hacer con el paquete);
   - y al final de la trama el **CRC** (*Cyclic Redundancy Check* o código de redundancia cíclica): un valor calculado a partir del contenido de la trama que sirve para detectar si los bits se corrompieron en el camino.
3. **Conversión a señal física (transceptor PHY — Capa Física / L1):** el transceptor transforma esa secuencia de bits en fenómenos físicos según el medio:
   - **Ethernet sobre cobre (par trenzado):** convierte los bits en variaciones de voltaje que se transmiten de forma diferencial por los pares de cables trenzados (por ejemplo, enlaces de **1, 2,5 o 10 Gbps**, según categoría de cable, NIC y puerto del switch). La torsión de los pares y el transformador de aislamiento ayudan a cancelar interferencias externas.
   - **Fibra óptica:** el transceptor óptico (láser o LED) convierte los 0 y 1 en **pulsos de luz** que viajan por el núcleo de la fibra; en recepción, un fotodiodo hace la conversión inversa. La luz no sufre interferencia electromagnética ni riesgo de sobretensión por inducción.
   - **Wi-Fi (aire):** el módulo de radio convierte los bits en **ondas de radio** en las bandas de **2,4 GHz, 5 GHz o 6 GHz**, modulando propiedades de la onda como la **amplitud** y la **fase** (técnicas de modulación como QAM, *Quadrature Amplitude Modulation*). Las antenas emiten esa onda al aire.

   > **Criterio de SysAdmin (Wi-Fi y modulación):** cuantas más posiciones de amplitud y fase distingue una modulación (por ejemplo, QAM de orden alto), más bits transmite por cada símbolo y mayor es la velocidad teórica. Pero para distinguir esas posiciones hace falta una señal limpia respecto al ruido. Por eso una NIC Wi-Fi con buena señal (cerca del AP, sin paredes gruesas ni interferencia de otros equipos en 2,4 GHz) negocia velocidades altas, y al alejarse o sufrir interferencia baja el "ancho de banda" negociado aunque el icono de conexión siga diciendo "conectado".

#### 2. Recepción de datos (del medio físico a la RAM)

Al recibir, la NIC hace exactamente el camino inverso:

1. **Reconstrucción de bits:** el transceptor PHY capta la señal física del medio (variaciones de voltaje en cobre, pulsos de luz en fibra u ondas de radio en Wi-Fi) y la vuelve a convertir en una secuencia de bits que arma la trama en el controlador MAC.
2. **Verificación de integridad (CRC):** el controlador recalcula el [CRC](../glosario.md#términos) a partir de los bits recibidos y lo compara con el CRC que traía la trama. Si no coinciden, la trama llegó dañada y **se descarta automáticamente** (la retransmisión, cuando corresponde, la resuelven capas superiores como TCP, no la NIC).
3. **Filtrado por dirección MAC:** en una red compartida o inalámbrica pueden llegar tramas destinadas a otros equipos. La NIC **descarta las tramas que no van dirigidas a su dirección MAC** (ni al *broadcast* ni a un grupo *multicast* al que esté suscrita), salvo que el SO la haya configurado en **modo promiscuo** (modo en el que acepta y entrega al sistema todas las tramas que escucha, algo habitual al usar analizadores de red como Wireshark o `tcpdump` para diagnosticar).
4. **Copia directa a la RAM mediante [DMA](../glosario.md#términos) (*Direct Memory Access*):** en lugar de obligar a la CPU a copiar byte por byte los datos desde los registros de la placa, la NIC escribe los datos válidos directamente en un búfer de la memoria RAM del equipo mediante DMA. Así la CPU queda libre para ejecutar el sistema operativo y las aplicaciones.
5. **Aviso al sistema operativo por interrupción (IRQ):** una vez los datos están en la RAM, la NIC genera una **interrupción** para avisarle al SO (a través del driver de red) que hay un paquete nuevo listo para procesar. Bajo tráfico muy intenso, las NIC modernas usan *interrupt moderation* (moderación de interrupciones) para agrupar varios paquetes en un solo aviso y no saturar a la CPU atendiendo interrupciones una por una.

Ese trabajo conjunto explica por qué una NIC no es solo "un enchufe de red": procesa encapsulado, detección de errores físicos, filtrado de tráfico ajeno y transferencia a memoria antes de molestar a la CPU.

### Qué define y especifica a una NIC en la práctica

Más allá de su funcionamiento interno, al elegir o diagnosticar un adaptador revisás sus especificaciones.

Qué define una NIC:

- **Velocidad:** 100 Mbps, 1 GbE, 2.5/5/10/25/40/100 GbE (según modelo).
- **Conector/medio:** RJ45 (cobre), SFP/SFP+ (módulo/fibra/DAC), antena (Wi-Fi).
- **Interfaz al equipo:** PCIe (x1/x4/x8), USB, o integrada.
- **MAC address:** identificador único de la interfaz en capa de enlace.
- **Offloads (concepto):** la NIC puede descargar tareas del CPU (checksum, segmentation) para rendimiento. Es decir, en lugar de hacer la CPU ciertos cálculos repetitivos sobre cada paquete (como verificar el checksum de TCP/IP o dividir segmentos grandes), los resuelve el propio chip de la NIC, complementando lo que ya vimos sobre DMA y moderación de interrupciones.

### Tipos de adaptadores

| Tipo | Uso típico |
|---|---|
| Ethernet onboard (RJ45 1 GbE) | PC y servidores básicos |
| NIC PCIe 1/10/25 GbE | Servidores, almacenamiento, virtualización |
| NIC SFP/SFP+ | Fibra o DAC en rack/datacenter |
| Adaptador USB-Ethernet | Portátiles sin puerto RJ45, diagnóstico rápido |
| Adaptador Wi-Fi (PCIe/USB) | Conexión inalámbrica |
| Adaptador celular (4G/5G) | Enlace de respaldo/WAN |

**Criterio de SysAdmin:** para servidores preferir NIC cableada y estable; verificar driver/soporte del SO antes de comprar (especialmente en Linux).

### Dónde seguir con redes

- Los cables, categorías UTP, fibra, módulos SFP, switches, routers, puntos de acceso y diagnóstico físico de red se explican en la siguiente lección: [04 · Redes físicas](./04-redes-fisicas.md).
- Para la ruta de estudio de protocolos, direccionamiento IP y CCNA ver [Ruta de estudio de redes](../network/guide.md), y para practicar en un laboratorio local ver [Redes LAN, Caddy y Tailscale](../../workshop/taller_redes_lan_caddy_tailscale-v2.md).

## Resumen: qué debe poder reconocer un SysAdmin en una PC

- Componentes internos: placa madre, CPU, RAM, PSU, discos, GPU, ventiladores.
- Conectores y cables: alimentación, SATA/NVMe, PCIe, USB, video, RJ45/SFP.
- Estado físico: LEDs POST, LEDs de NIC/switch, discos hot-swap, ventilación, polvo.

## Fuentes consultadas

- HP: [¿Qué es un chipset?](https://www.hp.com/mx-es/shop/tech-takes/como-funciona-una-computadora/que-es-un-chipset)
- Kingston: [¿Qué es la memoria de computadora?](https://www.kingston.com/latam/blog/pc-performance/what-is-computer-memory)
- Crucial: [What is computer memory (RAM)?](https://www.crucial.com/articles/about-memory/support-what-does-computer-memory-do)

---

**Navegación:** [← 02 · Electrónica y electricidad](./02-electronica-y-electricidad.md) · [Índice del módulo](./README.md) · [04 · Redes físicas →](./04-redes-fisicas.md)
