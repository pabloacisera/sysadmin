# Placa madre (Motherboard)

La placa madre es la base física, eléctrica y de comunicación de la computadora. Interconecta el procesador, la memoria, el almacenamiento, la fuente de alimentación, los periféricos y las placas de expansión.

No es literalmente un "sistema nervioso": esa metáfora ayuda a entenderla, pero técnicamente cumple dos funciones principales:

- Distribuir energía eléctrica hacia todos los componentes.
- Transportar datos entre ellos mediante pistas, buses y protocolos.

<img src="../statics/img/motherboard.jpeg" width="900">

## Qué es el chipset

El chipset es un conjunto de circuitos integrados soldados a la placa madre que gestiona el flujo de datos entre la CPU, la memoria, el almacenamiento y los periféricos [17]. También determina qué procesadores, módulos de RAM, puertos y ranuras de expansión son compatibles con la placa.

En las placas modernas suele estar formado por uno o pocos chips. En plataformas Intel se lo conoce como PCH (*Platform Controller Hub*); en AMD se lo llama simplemente chipset.

El chipset no controla absolutamente todo el tráfico. La CPU tiene su propio controlador de memoria y varias líneas PCIe directas, normalmente destinadas a la GPU principal y a uno o dos SSD NVMe. El chipset se encarga sobre todo de concentrar y administrar los puertos USB, SATA, LAN, audio, ranuras PCIe adicionales y otras conexiones de expansión.

En resumen: la CPU es el procesador central; el chipset es el concentrador de periféricos y expansión. La RAM y la GPU principal suelen comunicarse directamente con la CPU.

## Alimentación y VRM

### VRM

VRM significa *Voltage Regulator Module* o módulo regulador de voltaje. Es el conjunto de componentes que convierte y estabiliza el voltaje que recibe la CPU, la GPU, la memoria u otros componentes [1].

En una placa madre, el VRM del procesador recibe normalmente 12 V desde la fuente de alimentación y los reduce a un voltaje mucho menor, que suele estar entre 1,0 V y 1,5 V según el modelo de CPU y su estado de carga.

Un VRM moderno funciona como un convertidor *buck*: una fuente conmutada de corriente continua a corriente continua que reduce la tensión con alta eficiencia.

### Regulador de voltaje

Un regulador de voltaje es un circuito que mantiene estable la tensión de salida aunque cambien la carga o la tensión de entrada.

Puede ser de dos tipos principales:

- Lineal: disipa el exceso de energía en forma de calor. Es simple y entrega una señal limpia, pero tiene baja eficiencia cuando la diferencia de voltaje es grande.
- Conmutado: enciende y apaga transistores a gran velocidad para transferir energía. Es más eficiente y genera menos calor, aunque produce pequeñas ondulaciones que deben filtrarse.

El VRM de una placa madre es un regulador conmutado.

### MOSFET

MOSFET significa *Metal-Oxide-Semiconductor Field-Effect Transistor*, o transistor de efecto de campo de óxido metálico y semiconductor. Es un transistor que funciona como un interruptor controlado por voltaje [29].

Tiene tres terminales principales:

- Compuerta (*gate*): controla si el transistor conduce o no.
- Drenador (*drain*): por donde entra la corriente.
- Fuente (*source*): por donde sale la corriente hacia el circuito.

En el VRM, los MOSFET se encienden y apagan miles o millones de veces por segundo. Los MOSFET de lado alto conectan los 12 V a la bobina; los de lado bajo conectan la bobina a tierra. Así se transfiere energía en pequeñas dosis controladas.

Los MOSFET no regulan el voltaje por sí solos: son los interruptores rápidos del sistema. Su resistencia interna cuando están encendidos se llama \(R_{DS(on)}\). Cuanto menor sea, menos calor generan y más corriente pueden soportar.

### Bobina o inductor

La bobina almacena energía en un campo magnético y se opone a los cambios bruscos de corriente [30]. Cuando la corriente que la atraviesa aumenta, acumula energía; cuando la corriente intenta disminuir, la libera para mantener el flujo.

En el VRM, la bobina trabaja junto con los MOSFET y los capacitores. Cuando el MOSFET de lado alto conduce, la bobina acumula energía; cuando se apaga, la bobina libera esa energía hacia la salida. Así se suaviza la corriente que recibe la CPU.

Físicamente puede verse como un componente cilíndrico con alambre enrollado, o como un bloque cuadrado encapsulado en las placas modernas. En las placas madre suele llamarse *choke*.

### Capacitor

Un capacitor almacena carga eléctrica en un campo eléctrico y se opone a los cambios bruscos de voltaje [30]. Se usa para filtrar, suavizar y estabilizar la tensión.

En el VRM, el capacitor absorbe las variaciones rápidas de voltaje y entrega energía momentánea cuando la carga la necesita. Así reduce el rizado, es decir, las pequeñas ondulaciones que quedan después de la conmutación.

En placas modernas suelen usarse capacitores sólidos o de polímero, más duraderos y estables que los electrolíticos comunes.

### Diferencia entre bobina y capacitor

Ambos almacenan energía, pero lo hacen de forma distinta y cumplen funciones diferentes.

| Aspecto | Bobina o inductor | Capacitor |
|---|---|---|
| Qué almacena | Energía en un campo magnético | Energía en un campo eléctrico |
| Se opone a | Cambios bruscos de corriente | Cambios bruscos de voltaje |
| Comportamiento con la frecuencia | Bloquea mejor las señales de alta frecuencia | Deja pasar mejor las señales de alta frecuencia |
| Función en el VRM | Transferir energía y suavizar la corriente | Filtrar y suavizar el voltaje de salida |
| Unidad típica | Henrios (H), microhenrios (\(\mu H\)) | Faradios (F), microfaradios (\(\mu F\)) |

La diferencia clave es esta: la bobina intenta mantener constante la corriente; el capacitor intenta mantener constante la tensión.

Una analogía útil: la bobina es como un volante de inercia que mantiene el flujo; el capacitor es como un tanque pequeño que mantiene la presión. No hacen lo mismo aunque ambos "guarden" energía.

### Controlador PWM

El controlador PWM es el chip que decide cuándo encender cada fase del VRM. PWM significa *Pulse Width Modulation* o modulación por ancho de pulso.

El controlador recibe de la CPU una señal que indica qué voltaje necesita y ajusta el tiempo que permanecen encendidos los MOSFET de cada fase. Luego envía esa orden a los drivers, que encienden y apagan los transistores.

El controlador PWM no es el chipset. Es un circuito integrado específico del VRM, a veces llamado *PWM controller* o *VRM controller*. Las bobinas y los capacitores filtran la energía conmutada para que la CPU reciba una tensión continua y estable.

## Transformador y fuente de alimentación

Un transformador no convierte directamente 220 V de corriente alterna en 12 V, 6 V o 3,3 V de corriente continua. Lo que hace es transferir energía entre dos bobinas mediante inducción magnética, cambiando el nivel de corriente alterna y aportando aislamiento eléctrico.

La relación de vueltas entre el bobinado primario y el secundario determina si la tensión sube o baja.

Para obtener corriente continua hacen falta etapas adicionales:

1. Rectificación: convierte la corriente alterna en continua.
2. Filtrado: suaviza las variaciones mediante capacitores.
3. Regulación: mantiene estable el voltaje final.

En una fuente de PC conmutada, los 220 V de alterna se rectifican a continua de alto voltaje, se conmutan a alta frecuencia, pasan por un transformador pequeño y luego se rectifican y filtran en el secundario. Eso permite generar los distintos rieles con buen rendimiento y aislamiento.

Una fuente ATX moderna no entrega 6 V. Los rieles estándar son:

- 12 V: motores, GPU, CPU a través del conector EPS y placas de expansión.
- 5 V: algunos periféricos y componentes internos.
- 3,3 V: memoria y parte de la lógica de la placa.
- -12 V: usos legacy, cada vez menos frecuentes.
- 5 VSB: alimentación de standby, activa incluso con el equipo apagado.

El CPU no recibe los 3,3 V directamente. Recibe 12 V por el conector EPS de 8 pines, y su VRM los reduce a aproximadamente 1,0–1,5 V. La GPU recibe 12 V por los conectores PCIe de 8 pines y también tiene su propio VRM.

## Buses y PCIe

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

## Fuentes consultadas

- HP: [¿Qué es un chipset?](https://www.hp.com/mx-es/tech-takes/componentes/conceptos/que-es-un-chipset.html)
- HP: [VRM: qué es y cómo funciona](https://www.hp.com/es-es/shop/tech-insights/modulo-regulador-de-voltaje)
- Tom's Hardware: [What Is a MOSFET?](https://www.tomshardware.com/reviews/mosfet-defintion-transistor-pc-motherboard-psu-explained,6343.html)
- Definición.de: [Bobina](https://definicion.de/bobina/)

# Procesador (CPU)

## Qué es

El procesador, también llamado CPU (*Central Processing Unit* o unidad central de procesamiento), es el componente que interpreta y ejecuta las instrucciones de los programas. Recibe datos, realiza operaciones aritméticas y lógicas, toma decisiones y coordina el funcionamiento general del sistema.

Un microprocesador es la implementación de la CPU en uno o pocos circuitos integrados. En una computadora personal, el término "procesador" suele referirse al chip que se instala en el zócalo de la placa madre.

No es literalmente un "cerebro": no piensa ni entiende el significado de lo que hace. Ejecuta instrucciones codificadas en binario, una detrás de otra, a enorme velocidad.

## Para qué sirve

El procesador se encarga de:

- Ejecutar las instrucciones de los programas.
- Realizar cálculos enteros y de punto flotante.
- Comparar valores y tomar decisiones lógicas.
- Leer y escribir datos en memoria.
- Coordinar el flujo de información entre la memoria, los dispositivos de entrada/salida y otros componentes.
- Atender interrupciones y eventos del sistema.

En un equipo moderno, la CPU también integra el controlador de memoria, parte de la conectividad PCIe y, en muchos casos, una GPU integrada. Por eso ya no es solo un "calculador": es un sistema completo dentro de un chip.

## Cómo está construido

Un procesador moderno es un circuito integrado fabricado sobre una oblea de silicio. Dentro de su encapsulado hay un dado (*die*) con miles de millones de transistores interconectados en varias capas de metal.

A grandes rasgos, está formado por:

### Núcleos

Un núcleo es una unidad de procesamiento individual dentro de la CPU [35]. Cada núcleo puede ejecutar instrucciones de forma relativamente independiente.

Un procesador con 8 núcleos físicos puede atender 8 tareas en paralelo, aunque el sistema operativo reparte el trabajo entre muchos más procesos. Si tiene *Hyper-Threading* o SMT, cada núcleo físico puede presentarse como dos núcleos lógicos, pero no duplica los recursos físicos.

### Unidad de control

La unidad de control (*Control Unit* o CU) dirige el funcionamiento del procesador. Se encarga de buscar instrucciones, decodificarlas y coordinar qué unidades deben ejecutarlas.

También administra el flujo de datos entre los registros, la memoria caché y la unidad aritmético-lógica.

### Unidad aritmético-lógica

La ALU (*Arithmetic Logic Unit*) realiza operaciones matemáticas y lógicas: sumas, restas, comparaciones, operaciones bit a bit y otras funciones básicas.

Muchos procesadores tienen además una unidad de punto flotante (*FPU*) especializada en números decimales y operaciones científicas.

### Registros

Los registros son pequeñas memorias internas, extremadamente rápidas, que guardan los datos con los que la CPU está trabajando en ese instante.

Son mucho más rápidos que la caché y la RAM, pero también mucho más pequeños. Guardan operandos, resultados temporales, direcciones de memoria y el estado de las instrucciones.

### Memoria caché

La caché es una memoria pequeña y rápida que guarda datos e instrucciones de uso frecuente para evitar que la CPU tenga que ir siempre a la RAM.

Se organiza en niveles:

- L1: la más pequeña y rápida; suele estar dentro de cada núcleo.
- L2: más grande y algo más lenta; puede ser privada por núcleo o compartida.
- L3: más grande y compartida entre varios núcleos.

La caché no reemplaza a la RAM: la complementa. Guarda lo que se está usando ahora para reducir la latencia.

### Controlador de memoria

El controlador de memoria es la parte del procesador que gestiona el acceso a la RAM. Regula las señales entrantes y salientes de los módulos de memoria y reparte el ancho de banda entre los núcleos.

En las arquitecturas modernas está integrado en la CPU, no en el chipset. Por eso la memoria se comunica directamente con el procesador.

### Interconexión interna

Los núcleos, la caché, el controlador de memoria y los demás bloques se comunican mediante una red de interconexión interna. Puede recibir nombres como *ring bus*, *mesh* o *fabric* según el fabricante.

Esa red transporta datos y órdenes entre los distintos bloques. Su diseño influye en la latencia y en el rendimiento cuando muchos núcleos trabajan a la vez.

### Reloj

El procesador trabaja sincronizado por una señal de reloj. La frecuencia, medida en gigahercios (GHz), indica cuántos ciclos por segundo puede realizar el circuito.

Un ciclo de reloj no equivale a una instrucción completa. Una instrucción puede necesitar varios ciclos, y un procesador moderno puede ejecutar varias instrucciones por ciclo gracias al paralelismo interno.

### Memoria integrada y otros bloques

Además de los núcleos, el procesador puede incluir:

- GPU integrada para gráficos básicos.
- Controlador PCIe para tarjetas gráficas y SSD NVMe.
- Controlador de memoria para RAM DDR.
- Motor de cifrado y aceleradores específicos.
- Bloques de gestión de energía y sensores térmicos.

## Cómo se fabrica

El proceso de fabricación es complejo y se realiza en salas limpias:

1. Se parte de una oblea de silicio ultrapuro.
2. Se aplican capas de materiales fotosensibles y se exponen a luz ultravioleta mediante fotolitografía.
3. Se graban patrones microscópicos y se dopa el silicio para crear zonas conductoras y aislantes.
4. Se depositan capas de metal para conectar los transistores.
5. Se corta la oblea en dados y cada dado se encapsula en un chip.
6. El chip se monta en un sustrato con contactos eléctricos y se cubre con un disipador o *heat spreader*.

El tamaño de los transistores se mide en nanómetros, aunque el número comercial del proceso no equivale exactamente al tamaño físico de una parte del transistor. Es una denominación tecnológica.

## Cómo funciona

El ciclo básico de ejecución se conoce como *fetch-decode-execute*:

1. Fetch: la CPU busca la próxima instrucción en memoria.
2. Decode: la unidad de control interpreta qué operación debe realizar.
3. Execute: la ALU o la unidad correspondiente realiza la operación.
4. Write-back: el resultado se guarda en un registro o en memoria.

Los procesadores modernos no siguen este ciclo de forma estrictamente secuencial. Usan ejecución fuera de orden, ejecución especulativa, múltiples unidades de ejecución y predicción de saltos para mantener ocupadas sus unidades internas.

También tienen varios niveles de caché y un sistema de interrupciones que les permite responder a eventos externos sin detener por completo lo que estaban haciendo.

## Parámetros importantes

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

## Tipos de procesador

- De escritorio: priorizan rendimiento y capacidad de refrigeración.
- De portátil: priorizan eficiencia energética y bajo consumo.
- De servidor: priorizan núcleos, memoria, confiabilidad y soporte ECC.
- De móvil o embebido: integran CPU, GPU, módem y otros bloques en un SoC.

# Memoria RAM

## Qué es

La memoria RAM (*Random Access Memory* o memoria de acceso aleatorio) es una memoria temporal que el sistema operativo usa para guardar los programas y los datos que se están ejecutando en ese momento [32].

Es de acceso aleatorio porque se puede acceder a cualquier posición en un tiempo relativamente similar, sin tener que recorrer todo el contenido desde el principio como en una cinta.

La RAM es volátil: pierde su contenido cuando se corta la alimentación. Por eso no sirve para guardar archivos de forma permanente; para eso están el SSD, el disco duro o la memoria flash.

## Para qué sirve

La RAM funciona como el espacio de trabajo inmediato del sistema:

- Carga el sistema operativo y los programas en ejecución.
- Guarda los datos que los programas están usando.
- Permite que la CPU acceda rápidamente a instrucciones y datos.
- Actúa como intermediaria entre la caché de la CPU y el almacenamiento.
- Mantiene múltiples procesos abiertos al mismo tiempo.

Cuando lack RAM, el sistema empieza a usar el disco como memoria virtual. Eso es mucho más lento y produce la sensación de que el equipo se arrastra.

## Cómo está construida

Un módulo de RAM es una pequeña placa de circuito impreso con varios chips de memoria soldados, contactos dorados en el borde y, en los módulos modernos, un chip SPD que guarda información sobre sus características.

Los tipos físicos más comunes son:

- DIMM: módulos largos para computadoras de escritorio.
- SO-DIMM: módulos más cortos para portátiles y equipos compactos.

### Celda DRAM

La RAM principal usa tecnología DRAM (*Dynamic Random Access Memory*). Cada celda básica está formada por un transistor y un capacitor:

- El capacitor almacena una carga eléctrica que representa un bit.
- El transistor actúa como una compuerta que permite leer o escribir esa carga.

Si el capacitor tiene carga, se interpreta como un 1; si está descargado, como un 0. En la práctica se usan niveles de tensión y umbrales, no una carga ideal perfecta.

Como el capacitor pierde carga con el tiempo, la DRAM necesita refrescarse constantemente. Ese refresco es una de las razones por las que la DRAM es más lenta que la SRAM usada en la caché.

### SRAM y DRAM

La SRAM (*Static RAM*) se usa en las cachés de la CPU. Está formada por varios transistores por celda, no necesita refresco y es muy rápida, pero también es cara y ocupa mucho espacio.

La DRAM usa una celda más simple y densa, por eso permite fabricar módulos de gran capacidad a bajo costo. Es más lenta que la SRAM, pero mucho más barata por gigabyte.

### Organización interna

Cada chip de memoria se organiza en bancos, filas y columnas. Para acceder a un dato, el controlador de memoria activa una fila, lee o escribe una columna y luego cierra la fila.

Ese proceso introduce latencias que se miden en ciclos de reloj. La latencia CAS, por ejemplo, indica cuántos ciclos tarda la memoria en entregar un dato solicitado.

### Canales

Los módulos se conectan al controlador de memoria mediante canales. Un sistema de doble canal puede acceder a dos módulos en paralelo, lo que aumenta el ancho de banda disponible.

Por eso conviene instalar la memoria en las ranuras correctas según el manual de la placa madre. Poner dos módulos en el canal equivocado puede hacer que funcionen en modo de canal único.

## Cómo funciona

Cuando un programa necesita un dato, la CPU primero busca en sus registros y en la caché. Si no lo encuentra, lo pide a la RAM. Si tampoco está allí, el sistema operativo lo carga desde el almacenamiento.

La RAM no "piensa" ni procesa: solo almacena y entrega datos. Su velocidad se mide por dos parámetros principales:

- Ancho de banda: cuántos datos puede transferir por segundo.
- Latencia: cuánto tarda en entregar un dato solicitado.

Un módulo con mayor frecuencia tiene más ancho de banda, pero puede tener latencias más altas. Por eso no siempre la frecuencia más alta es automáticamente la mejor opción.

## Tipos de DDR

| Generación | Característica general |
|---|---|
| DDR3 | Generación antigua, voltajes más altos y menor densidad |
| DDR4 | Común en equipos de escritorio y portátiles recientes |
| DDR5 | Mayor ancho de banda y subcanales internos más pequeños |

DDR significa *Double Data Rate*: transfiere datos tanto en el flanco de subida como en el de bajada de la señal de reloj. Por eso su velocidad efectiva es mayor que la frecuencia base del reloj.

Las generaciones no son compatibles físicamente entre sí. Una ranura DDR4 no acepta un módulo DDR5, y viceversa.

## Perfiles y configuración

Los módulos modernos incluyen perfiles de configuración como XMP en Intel o EXPO en AMD. Esos perfiles ajustan frecuencia, voltaje y latencias para aprovechar la velocidad nominal del módulo.

Si no se activan, la memoria puede funcionar a una velocidad base más conservadora. Activarlos no garantiza que el sistema sea estable: depende del controlador de memoria, la placa madre y la calidad de los módulos.

En servidores y estaciones de trabajo se usa memoria ECC (*Error Correcting Code*), que detecta y corrige ciertos errores de un bit. No es habitual en equipos domésticos.

## Memoria no es almacenamiento

Es común confundir RAM con almacenamiento. No son lo mismo:

| Aspecto | RAM | Almacenamiento |
|---|---|---|
| Persistencia | Volátil: pierde datos sin energía | No volátil: conserva datos |
| Velocidad | Muy rápida | Más lenta |
| Función | Espacio de trabajo temporal | Guardar archivos y programas |
| Ejemplos | DDR4, DDR5 | SSD, HDD, pendrive |

La RAM guarda lo que se está usando ahora; el almacenamiento guarda lo que debe conservarse aunque el equipo se apague.