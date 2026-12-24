# Hardware y componentes físicos

Esta guía explica la parte física del trabajo de un [SysAdmin](./glosario.md#términos) (administrador de sistemas): qué componentes tiene una computadora, cómo se conectan, cómo se alimentan, cómo se diagnostican y en qué se diferencian una PC de escritorio y un [servidor](./glosario.md#términos).

La idea no es memorizar marcas, sino entender qué hace cada pieza, qué síntomas produce cuando falla y qué revisar antes de tocar nada.

## Mapa rápido

| Bloque | Qué responde |
|---|---|
| Placa madre, energía y buses | Cómo se conectan y alimentan los componentes |
| CPU | Quién ejecuta las instrucciones |
| RAM | Dónde trabaja el sistema en el momento |
| Almacenamiento | Dónde se guardan los datos |
| Fuente, refrigeración, gabinete, GPU | Qué hace falta para que el equipo sea estable y usable |
| Firmware y arranque | Cómo pasa el equipo de apagado a sistema operativo |
| Puertos, periféricos y diagnóstico | Cómo conectar y cómo detectar fallas físicas |
| Servidores y rack | Qué cambia cuando el equipo debe funcionar 24/7 |
| Adaptadores y artefactos de red | Cómo se conecta físicamente una red |

# Placa madre (Motherboard)

La placa madre es la base física, eléctrica y de comunicación de la computadora. Interconecta el [procesador](./glosario.md#términos) (CPU), la memoria, el almacenamiento, la fuente de alimentación, los periféricos y las placas de expansión.

No es literalmente un "sistema nervioso": esa metáfora ayuda a entenderla, pero técnicamente cumple dos funciones principales:

- Distribuir energía eléctrica hacia todos los componentes.
- Transportar datos entre ellos mediante pistas, buses y protocolos.

<img src="../statics/img/motherboard.jpeg" width="900">

## Qué es el chipset

El chipset es un conjunto de circuitos integrados soldados a la placa madre que gestiona el flujo de datos entre la CPU, la memoria, el almacenamiento y los periféricos. También determina qué procesadores, módulos de RAM, puertos y ranuras de expansión son compatibles con la placa.

En las placas modernas suele estar formado por uno o pocos chips. En plataformas Intel se lo conoce como PCH (*Platform Controller Hub*); en AMD se lo llama simplemente chipset.

El chipset no controla absolutamente todo el tráfico. La CPU tiene su propio controlador de memoria y varias líneas PCIe directas, normalmente destinadas a la GPU principal y a uno o dos SSD NVMe. El chipset se encarga sobre todo de concentrar y administrar los puertos USB, SATA, LAN, audio, ranuras PCIe adicionales y otras conexiones de expansión.

En resumen: la CPU es el procesador central; el chipset es el concentrador de periféricos y expansión. La RAM y la GPU principal suelen comunicarse directamente con la CPU.

## Alimentación y VRM

### VRM

VRM significa *Voltage Regulator Module* o módulo regulador de voltaje. Es el conjunto de componentes que convierte y estabiliza el voltaje que recibe la CPU, la GPU, la memoria u otros componentes.

En una placa madre, el VRM del procesador recibe normalmente 12 V desde la fuente de alimentación y los reduce a un voltaje mucho menor, que suele estar entre 1,0 V y 1,5 V según el modelo de CPU y su estado de carga.

Un VRM moderno funciona como un convertidor *buck*: una fuente conmutada de corriente continua a corriente continua que reduce la tensión con alta eficiencia.

### Regulador de voltaje

Un regulador de voltaje es un circuito que mantiene estable la tensión de salida aunque cambien la carga o la tensión de entrada.

Puede ser de dos tipos principales:

- Lineal: disipa el exceso de energía en forma de calor. Es simple y entrega una señal limpia, pero tiene baja eficiencia cuando la diferencia de voltaje es grande.
- Conmutado: enciende y apaga transistores a gran velocidad para transferir energía. Es más eficiente y genera menos calor, aunque produce pequeñas ondulaciones que deben filtrarse.

El VRM de una placa madre es un regulador conmutado.

### MOSFET

MOSFET significa *Metal-Oxide-Semiconductor Field-Effect Transistor*, o transistor de efecto de campo de óxido metálico y semiconductor. Es un transistor que funciona como un interruptor controlado por voltaje.

Tiene tres terminales principales:

- Compuerta (*gate*): controla si el transistor conduce o no.
- Drenador (*drain*): por donde entra la corriente.
- Fuente (*source*): por donde sale la corriente hacia el circuito.

En el VRM, los MOSFET se encienden y apagan miles o millones de veces por segundo. Los MOSFET de lado alto conectan los 12 V a la bobina; los de lado bajo conectan la bobina a tierra. Así se transfiere energía en pequeñas dosis controladas.

Los MOSFET no regulan el voltaje por sí solos: son los interruptores rápidos del sistema. Su resistencia interna cuando están encendidos se llama \(R_{DS(on)}\). Cuanto menor sea, menos calor generan y más corriente pueden soportar.

### Bobina o inductor

La bobina almacena energía en un campo magnético y se opone a los cambios bruscos de corriente. Cuando la corriente que la atraviesa aumenta, acumula energía; cuando la corriente intenta disminuir, la libera para mantener el flujo.

En el VRM, la bobina trabaja junto con los MOSFET y los capacitores. Cuando el MOSFET de lado alto conduce, la bobina acumula energía; cuando se apaga, la bobina libera esa energía hacia la salida. Así se suaviza la corriente que recibe la CPU.

Físicamente puede verse como un componente cilíndrico con alambre enrollado, o como un bloque cuadrado encapsulado en las placas modernas. En las placas madre suele llamarse *choke*.

### Capacitor

Un capacitor almacena carga eléctrica en un campo eléctrico y se opone a los cambios bruscos de voltaje. Se usa para filtrar, suavizar y estabilizar la tensión.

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
## Fuente de alimentación (PSU)

La PSU (*Power Supply Unit*, fuente de alimentación) convierte la energía de la red eléctrica (corriente alterna) en las tensiones de corriente continua que usan los componentes de la computadora.

Un transformador no convierte directamente 220 V de corriente alterna en 12 V o 3,3 V de corriente continua. Lo que hace es transferir energía entre dos bobinas mediante inducción magnética, cambiando el nivel de corriente alterna y aportando aislamiento eléctrico. La relación de vueltas entre el bobinado primario y el secundario determina si la tensión sube o baja.

Para obtener corriente continua hacen falta etapas adicionales:

1. Rectificación: convierte la corriente alterna en continua.
2. Filtrado: suaviza las variaciones mediante capacitores.
3. Regulación: mantiene estable el voltaje final.

En una fuente de PC conmutada, la entrada se rectifica a continua de alto voltaje, se conmuta a alta frecuencia, pasa por un transformador pequeño y luego se rectifica y filtra en el secundario. Eso permite generar los distintos rieles con buen rendimiento y aislamiento.

### Rieles y conectores

Una fuente ATX moderna no entrega 6 V. Los rieles estándar son:

- 12 V: CPU (a través del VRM), GPU, motores y placas de expansión.
- 5 V: algunos periféricos y circuitos internos.
- 3,3 V: memoria y parte de la lógica de la placa.
- -12 V: usos legacy, cada vez menos frecuentes.
- 5 VSB (*standby*): alimentación de espera, activa incluso con el equipo apagado.

Conectores habituales:

| Conector | Para qué sirve |
|---|---|
| 24 pines ATX | Alimentación principal de la placa madre |
| EPS 4+4 / 8 pines | Alimentación dedicada de la CPU (llega al VRM) |
| PCIe 6+2 / 8 pines | Alimentación de GPU dedicada |
| SATA power | Discos SATA, SSD 2,5", algunos accesorios |
| Molex 4 pines | Accesorios/legacy (ventiladores, adaptadores) |

El CPU no recibe 3,3 V directamente. Recibe 12 V por el conector EPS y su VRM los reduce a aproximadamente 1,0–1,5 V. La GPU recibe 12 V por los conectores PCIe y también tiene su propio VRM.

### Formato, eficiencia y seguridad

- **Form factor (tamaño físico):** ATX (el más común en escritorio/servidor torre), SFX (equipos chicos). Debe coincidir con el gabinete.
- **Potencia (W):** debe cubrir el consumo real con margen. Dimensionar por la suma de CPU+GPU+discos+periféricos y picos de carga, no solo por el "máximo" del gabinete.
- **Eficiencia (80 PLUS):** certifica cuánta energía se desperdicia como calor (Bronze/Gold/Platinum, etc.). Más eficiencia = menos calor y menos consumo eléctrico para la misma potencia entregada.
- **Modularidad:** no modular, semi-modular o modular (cables desmontables). Afecta orden y flujo de aire.
- **Protecciones:** OCP (sobre-corriente), OVP (sobre-voltaje), UVP (bajo-voltaje), SCP (corto-circuito), OTP (sobre-temperatura). Son importantes para no dañar componentes ante fallas.
- **PFC activo:** corrige el factor de potencia; es estándar en fuentes modernas.

**Criterio de SysAdmin:** ante reinicios aleatorios, apagados bajo carga o olor a quemado, la PSU entra en la lista de sospechosos. Nunca abrir una fuente para "repararla": tiene capacitores que pueden retener carga peligrosa.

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

Detalles prácticos para no confundirse:

- **Tamaño físico vs eléctrico:** una ranura puede ser físicamente x16 pero cableada a x4/x8 (lo define la placa). Importa para GPUs y NICs.
- **Líneas CPU vs chipset:** las de CPU son de menor latencia y más directas (GPU/NVMe principal); las del chipset comparten enlace con el resto.
- **Bifurcación:** algunas plataformas pueden dividir x16 en x8/x8 (útil para dos GPUs o adaptadores).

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
# Procesador (CPU)

<img src="../statics/procesador.png" width="900">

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

Un núcleo es una unidad de procesamiento individual dentro de la CPU. Cada núcleo puede ejecutar instrucciones de forma relativamente independiente.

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

<img src="../statics/memoria_ram.png" width="900">

## Qué es

La memoria RAM (*Random Access Memory* o memoria de acceso aleatorio) es una memoria temporal que el sistema operativo usa para guardar los programas y los datos que se están ejecutando en ese momento.

Es de acceso aleatorio porque se puede acceder a cualquier posición en un tiempo relativamente similar, sin tener que recorrer todo el contenido desde el principio como en una cinta.

La RAM es volátil: pierde su contenido cuando se corta la alimentación. Por eso no sirve para guardar archivos de forma permanente; para eso están el SSD, el disco duro o la memoria flash.

## Para qué sirve

La RAM funciona como el espacio de trabajo inmediato del sistema:

- Carga el sistema operativo y los programas en ejecución.
- Guarda los datos que los programas están usando.
- Permite que la CPU acceda rápidamente a instrucciones y datos.
- Actúa como intermediaria entre la caché de la CPU y el almacenamiento.
- Mantiene múltiples procesos abiertos al mismo tiempo.

Cuando falta RAM, el sistema empieza a usar el disco como memoria virtual (*swap*). Eso es mucho más lento y produce la sensación de que el equipo se arrastra.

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

## ECC y memoria de servidor

ECC (*Error Correcting Code*) es memoria que puede detectar y corregir ciertos errores de un bit. Es importante en servidores porque un bit corrupto puede romper datos, servicios o máquinas virtuales sin avisar.

Tipos que conviene reconocer:

- **UDIMM:** sin buffer/registro (común en PC).
- **RDIMM (Registered):** tiene registro; reduce carga eléctrica sobre el controlador de memoria y permite más capacidad (común en servidores).
- **LRDIMM:** usa buffer para grandes capacidades (servidores de alta densidad).

No todas las CPUs/placas soportan ECC ni todos los tipos. Es una decisión de plataforma, no solo de "comprar otro módulo".

## Memoria no es almacenamiento

Es común confundir RAM con almacenamiento. No son lo mismo:

| Aspecto | RAM | Almacenamiento |
|---|---|---|
| Persistencia | Volátil: pierde datos sin energía | No volátil: conserva datos |
| Velocidad | Muy rápida | Más lenta |
| Función | Espacio de trabajo temporal | Guardar archivos y programas |
| Ejemplos | DDR4, DDR5 | SSD, HDD, pendrive |

La RAM guarda lo que se está usando ahora; el almacenamiento guarda lo que debe conservarse aunque el equipo se apague.
# Almacenamiento

El almacenamiento guarda datos de forma persistente: sistema operativo, programas, configuraciones y archivos. A diferencia de la RAM, no pierde el contenido al apagar el equipo.

## HDD (disco duro mecánico)

Guarda los datos en platos magnéticos que giran. Un brazo con cabezales de lectura/escritura se mueve sobre ellos para leer o grabar. Es barato por gigabyte, pero lento y sensible a golpes.

<img src="../statics/hdd.png" width="900">

Puntos clave para un SysAdmin:

- **Partes móviles:** un golpe o vibración puede dañar platos/cabezales.
- **Latencia mecánica:** el brazo debe posicionarse; por eso es mucho más lento que un SSD en accesos aleatorios.
- **Uso actual:** backups, almacenamiento masivo barato, archivado. Cada vez menos como disco de sistema.

## SSD (unidad de estado sólido)

Guarda los datos en chips de memoria flash NAND, sin partes móviles. Un controlador administra el acceso. Es mucho más rápido y silencioso que un HDD.

<img src="../statics/ssd.png" width="900">

Puntos clave:

- **Sin partes móviles:** mejor resistencia a golpes y menor latencia.
- **Controlador:** decide dónde se escriben los datos, hace wear leveling, garbage collection y corrección de errores.
- **Desgaste:** la flash NAND tiene ciclos de escritura limitados (se mide en TBW/DWPD). Para escritorio suele sobrar; para servidor hay que dimensionarlo.

## Interfaces y protocolos (no son lo mismo)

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

## M.2: tamaños y llaves

- Tamaños comunes: 2280 (22 mm de ancho, 80 mm de largo), también 2230/2242/2260/22110.
- Llaves (muescas): **M-key** (NVMe x4 típico), **B-key**, **B+M** (a menudo SATA o x2). La llave evita conectar lo incompatible.

## Características importantes de un SSD

- **Tipo de NAND:** SLC/MLC/TLC/QLC (de más duradera/cara a más densa/barata). Para servidor se prefiere mayor resistencia.
- **DRAM cache:** algunos SSD tienen DRAM para la tabla de mapeo; los DRAM-less usan HMB o son más lentos en cargas pesadas.
- **TBW/DWPD:** terabytes escritos / escrituras por día durante la garantía. Sirve para estimar vida útil.
- **SMART:** datos de autodiagnóstico del disco (errores, temperatura, sectores reasignados, desgaste). Revisarlo es básico en operación.

## Qué mirar como SysAdmin

- Confirmar si un M.2 es SATA o NVMe antes de comprar/reemplazar.
- No llenar SSD al 100%: necesita espacio libre para rendimiento y vida útil.
- Monitorear SMART y temperatura.
- Para servidores, usar discos con firmware y resistencia adecuados al workload (no todo SSD de consumo sirve para escrituras intensivas 24/7).
# GPU (tarjeta gráfica)

La GPU (*Graphics Processing Unit*) es un procesador especializado en operaciones paralelas. Su uso clásico es generar gráficos, pero también se usa para cómputo (IA, render, transcodificación).

## Integrada vs dedicada

| Tipo | Dónde está | Cuándo alcanza |
|---|---|---|
| Integrada (iGPU) | Dentro de la CPU o del SoC | Escritorio, oficina, servidor sin video pesado, consola/diagnóstico |
| Dedicada (dGPU) | Tarjeta PCIe propia | Juegos, 3D, CAD, IA, virtualización con passthrough, múltiples salidas |

## Componentes y conceptos

- **VRAM:** memoria propia de la GPU para texturas/framebuffers/datos. No es la RAM del sistema.
- **Interfaz:** normalmente PCIe x16 (ver sección PCIe). Puede consumir energía extra por conectores 6+2/8 pines.
- **Salidas de video:** HDMI, DisplayPort, DVI, VGA (legado).
- **Drivers:** la GPU necesita [driver](./glosario.md#términos) correcto; en Linux puede cambiar mucho el comportamiento (nouveau/nvidia, amdgpu, intel).
- **GPGPU:** uso de la GPU para cálculo general (CUDA/ROCm/OpenCL).

## Para SysAdmin

- Un servidor suele no necesitar GPU dedicada; la integrada o video básico por BMC alcanza para administración.
- Si hay GPU dedicada, revisar compatibilidad física (largo, slots), alimentación y refrigeración.
- En virtualización, "GPU passthrough" entrega una GPU a una VM; requiere soporte de plataforma (IOMMU/VT-d/AMD-Vi).

# Refrigeración y manejo térmico

Los componentes electrónicos transforman parte de la energía en calor. Si el calor no se extrae, sube la temperatura, baja el rendimiento (*thermal throttling*) y puede haber apagados o daño.

## Piezas y mecanismos

- **Disipador (heatsink):** bloque de metal (aluminio/cobre) que aumenta la superficie de intercambio.
- **Pasta térmica:** rellena microimperfecciones entre el chip/IHS y el disipador para mejorar la transferencia. Se degrada con el tiempo.
- **Heatspreader/IHS:** tapa metálica sobre el chip (CPU) que reparte calor hacia el disipador.
- **Ventilador:** mueve aire. Tamaños comunes 80/120/140 mm; en servidores, ventiladores de alta presión en formato chico.
- **Refrigeración líquida (AIO/custom):** traslada calor a un radiador con líquido; útil en cargas altas, pero agrega puntos de falla (bomba, fugas).

## Flujo de aire

- Lo habitual: aire frío entra por frente/abajo y sale caliente por atrás/arriba.
- **Presión positiva:** entra más aire del que sale (ayuda a reducir polvo con filtros).
- **Presión negativa:** sale más de lo que entra (mete polvo por rendijas).
- Evitar recircular aire caliente (cables desordenados, tapas abiertas mal usadas, polvo en filtros).

## Qué monitorear

- Temperatura CPU/GPU/discos/controladora.
- RPM de ventiladores.
- Eventos de throttling o apagado térmico.
- Polvo acumulado (mantenimiento preventivo).

**Criterio de SysAdmin:** "se apaga solo" o "baja rendimiento después de un rato" suele ser térmico, polvo, pasta, ventilador detenido o mala ventilación del rack/gabinete.

# Gabinete y form factors

El gabinete (chasis/case) sostiene y protege los componentes, organiza el flujo de aire y expone los puertos frontales.

## Form factors de placa madre

| Form factor | Tamaño aproximado | Uso típico |
|---|---|---|
| ATX | 305 × 244 mm | Escritorio/torre estándar, más ranuras |
| Micro-ATX (mATX) | 244 × 244 mm | Escritorio compacto |
| Mini-ITX | 170 × 170 mm | Equipos pequeños, pocas ranuras |
| E-ATX / SSI-EEB | más grande | Workstation/servidor (según plataforma) |

El gabinete, la placa madre y la fuente deben ser compatibles en formato.

## Partes a reconocer

- **Bahías:** 3,5" (HDD), 2,5" (SSD), 5,25" (legacy/ópticas).
- **Standoffs:** separadores que evitan que la placa madre haga cortocircuito contra el chasis.
- **Panel frontal:** botones power/reset, LEDs, USB/audio frontal (se conectan a headers de la placa).
- **Slots de expansión traseros:** para PCIe (GPU, NIC, HBA).
- **Filtros de polvo y gestión de cables:** afectan temperatura y mantenimiento.

# Firmware (UEFI/BIOS) y arranque

El firmware es software grabado en un chip de la placa madre. Inicializa el hardware y entrega el control al sistema operativo.

## BIOS vs UEFI

- **BIOS (legacy):** interfaz antigua, arranque MBR, limitaciones históricas.
- **UEFI:** reemplazo moderno. Soporta discos grandes (GPT), interfaz más rica, Secure Boot, drivers de arranque, red/preboot en algunos equipos.

## Qué hace el firmware

- POST: verifica CPU, RAM, GPU/video, dispositivos básicos.
- Inicializa controladores y buses.
- Aplica configuración guardada (orden de arranque, perfiles de memoria, virtualización).
- Carga el bootloader desde el disco/USB/red.

## Configuraciones que un SysAdmin toca seguido

- **Boot order:** desde qué disco/USB/red arrancar.
- **Secure Boot:** permite arrancar solo binarios firmados (puede bloquear instaladores o drivers no firmados).
- **XMP/EXPO:** perfil de velocidad de RAM.
- **Virtualización:** Intel VT-x/AMD-V, VT-d/IOMMU (necesario para hipervisores/passthrough).
- **Contraseña de firmware y boot:** control físico básico.
- **Fecha/hora:** depende del RTC.

## CMOS/RTC y batería

La configuración y el reloj en tiempo real se mantienen con energía. La batería típica es una CR2032 tipo moneda. Síntomas de batería agotada: hora/reset de fecha, pérdida de configuración, errores de arranque.

## Actualizar firmware

Actualizar BIOS/UEFI puede corregir compatibilidad (CPU/RAM) o bugs, pero es una operación de riesgo: un corte de energía a mitad puede dejar la placa inutilizable. Hacerlo solo con motivo, con energía estable y siguiendo el procedimiento del fabricante.

## Buses de arranque y particionado (lo mínimo)

- **MBR/Legacy:** esquema viejo, ligado a BIOS.
- **GPT/UEFI:** esquema moderno, múltiples particiones, requerido por flujos UEFI comunes.
- **Bootloader:** programa que carga el SO (ej. GRUB en Linux, Windows Boot Manager).
# Periféricos, puertos y conectores

Un SysAdmin conecta, diagnostica y a veces improvisa reemplazos. Reconocer puertos físicos ahorra tiempo.

## USB

| Tipo | Notas |
|---|---|
| USB-A | El rectangular clásico |
| USB-B / Mini / Micro | Impresoras, dispositivos viejos |
| USB-C | Reversible; puede llevar datos, video (DP Alt Mode) y energía (PD), depende del puerto |
| USB 2.0 / 3.x / USB4 | Distintas velocidades; el color/etiqueta ayuda pero no garantiza |

USB transporta datos y, según el caso, energía. "USB-C" describe la forma, no la velocidad ni las capacidades.

## Video

- **HDMI:** común en monitores/TV.
- **DisplayPort (DP):** común en PC; buena soporte de monitores de alta tasa.
- **VGA:** analógico, legado.
- **DVI:** legado digital/analógico según variante.

## Almacenamiento y expansión externos

- **SATA / eSATA:** discos.
- **SAS:** en servidores (ver sección servidores).
- **Thunderbolt (usa USB-C):** túnel PCIe/DP de alta velocidad (según versión).

## Audio y otros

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

Herramientas útiles del repo: [Memtest86+](../tools/memtest.md) (RAM), [SystemRescue](../tools/system-rescue.md) (rescate), [ShredOS](../tools/shredos.md) (borrado seguro), [Super Grub2 Disk](../tools/supergrub.md) (arranque).

## Seguridad eléctrica y ESD

- Apagar y desconectar antes de abrir (y descargar energía residual manteniendo power unos segundos con la fuente apagada).
- **ESD (descarga electrostática):** puede dañar componentes sin que se note al instante. Tocar metal del chasis conectado a tierra, trabajar en superficie limpia, evitar alfombras/sintéticos; pulsera antiestática si hay.
- Nunca abrir PSU ni monitores/CRT.
- Cuidado con bordes del chasis y ventiladores.

# Servidores

## Un servidor también es una computadora

Un servidor es una computadora diseñada para atender solicitudes de otros equipos (clientes) a través de una red. Tiene los mismos bloques que una PC: placa madre, procesador, memoria, almacenamiento y fuente de alimentación. Lo que cambia es la escala, la redundancia y la forma de operarlo.

Está pensado para funcionar sin parar, atender muchas solicitudes simultáneas y administrarse de forma remota.

## Traslado de conceptos: PC vs servidor

| Parte | PC de escritorio | Servidor |
|---|---|---|
| Forma | Torre bajo el escritorio | Chasis plano montado en un rack, medido en U |
| Procesador | 1 CPU con pocos núcleos | 1 o más CPU con muchos núcleos y más canales de memoria |
| Memoria | RAM estándar | RAM ECC (y a menudo RDIMM/LRDIMM) |
| Almacenamiento | Uno o dos discos fijos | Bahías *hot-swap* en el frente, normalmente en RAID |
| Alimentación | Una fuente | Dos fuentes redundantes y reemplazables en caliente |
| Gestión | Teclado y monitor | Gestión remota BMC/IPMI/iDRAC/iLO: reiniciar y diagnosticar sin acceso físico |
| Uso | Interactivo, por horas | Continuo, 24/7 |

### Conceptos nuevos

- **ECC (Error Correcting Code):** memoria que corrige errores de un bit para evitar corrupción de datos.
- **RAID:** combinar varios discos para ganar velocidad, tolerancia a fallos o ambas.
- **Hot-swap:** cambiar un disco o una fuente con el equipo encendido.
- **BMC/IPMI:** controlador independiente en la placa que permite administrar el servidor aunque esté apagado o el SO colgado.
- **Backplane:** placa del frente del chasis que conecta las bahías de discos con la controladora/placa madre.

## RAID (lo esencial para operar)

RAID (*Redundant Array of Independent Disks*) combina discos físicos para presentar uno o más volúmenes.

| Nivel | Idea | Tolerancia | Nota |
|---|---:|---:|---|
| RAID 0 | *Striping* (reparte datos) | 0 discos | Más rápido, sin redundancia |
| RAID 1 | *Mirroring* (espejo) | 1 disco (en par) | Simple y seguro |
| RAID 5 | Paridad distribuida | 1 disco | Buen balance; rebuild costoso |
| RAID 6 | Doble paridad | 2 discos | Más seguro con discos grandes |
| RAID 10 (1+0) | Espejo + stripe | 1 por espejo (depende) | Buen rendimiento y tolerancia |

- **Hardware RAID:** controladora dedicada, caché y a veces BBU/supercap. El SO ve un volumen.
- **Software RAID:** lo maneja el SO (mdadm/ZFS). Más flexible, usa CPU/RAM del sistema.
- **HBA:** adaptador que expone discos "tal cual" a la controladora/SO (típico con ZFS/RAID por software).
- **Hot spare:** disco de reserva que entra en rebuild automático.
- **Rebuild:** reconstrucción tras fallo; durante el rebuild el arreglo queda vulnerable.

RAID no reemplaza backups: protege de caída de disco, no de borrado, ransomware o corrupción lógica.

## CPU, memoria y confiabilidad en servidor

- **Multi-socket:** más de un CPU físico en la misma placa; cada CPU tiene su memoria local.
- **NUMA (concepto):** acceder a memoria "local" del CPU es más rápido que a la del otro socket.
- **Más canales de memoria:** más ancho de banda para cargas paralelas.
- **RAS:** features de confiabilidad (ECC, scrubbing, spare ranks) para operar 24/7.

## Almacenamiento en servidor

- **Bahías hot-swap y caddies:** permiten cambiar un disco sin apagar.
- **Backplane:** interconecta bahías con la controladora; puede tener LEDs de estado/fallo.
- **SAS:** interfaz común en servidores (robusta, expande por expansores); convive con SATA. NVMe también se usa (U.2/U.3).
- **Controladora RAID vs HBA:** decidir según si querés RAID por hardware o por software.

## Gestión remota (BMC/IPMI/Redfish)

El BMC (*Baseboard Management Controller*) es una computadora chica dentro del servidor, con su propia red/firmware. Permite:

- Encender/apagar/resetear aunque el SO no responda.
- Consola remota (KVM over IP) y montaje de ISO virtual.
- Ver sensores (temperatura, ventiladores, voltajes, PSU).
- Acceso por interfaz web, IPMI o Redfish; nombres comerciales: iDRAC (Dell), iLO (HPE), etc.

También existe el acceso por **consola serial** (puerto COM/USB-serial) y el "crash cart" (monitor+teclado físico) para emergencias.

Buenas prácticas: poner la interfaz de gestión en red separada, credenciales fuertes y firmware actualizado.

## Form factors de servidor

- **Torre (tower):** como una PC grande; oficina pequeña.
- **Rack:** chasis horizontal para rack (1U/2U/4U).
- **Blade:** módulos que comparten chasis, energía y red; alta densidad.

## Qué es un rack

Un rack es un bastidor o armario metálico estandarizado donde se montan servidores, switches, almacenamiento, PDU y UPS en una sola estructura ordenada. Tiene 19 pulgadas de ancho entre rieles.

<img src="../statics/rack.png" width="900">

### La unidad de rack (U)

La altura se mide en unidades de rack: 1U equivale a 1,75 pulgadas, es decir, 44,45 mm. Cada equipo ocupa 1U, 2U, 4U o más. Un rack estándar de 42U puede alojar más de 30 equipos, según su configuración.

## Qué se ve en un rack

De arriba hacia abajo, lo habitual es:

- Switches de acceso, normalmente arriba (*top of rack*).
- Paneles de parcheo (*patch panels*) y cableado ordenado.
- Servidores de 1U y 2U apilados.
- Equipos de almacenamiento (*storage*), con muchas bahías de disco.
- UPS (sistema de alimentación ininterrumpida) en la parte baja, por su peso.

A los costados o atrás van las PDU (regletas de distribución eléctrica). Suelen ser dos por rack para alimentación redundante A+B, y las verticales no ocupan espacio U.

## Cómo se organiza un rack

| Elemento | Función |
|---|---|
| Rieles verticales | Postes con agujeros donde se atornillan los equipos |
| Rieles deslizantes | Permiten sacar el servidor como un cajón para repararlo |
| PDU | Reparte la energía a cada equipo |
| UPS | Respalda la energía ante cortes |
| Switch | Conecta los servidores entre sí y con la red |
| Patch panel | Ordena la terminación de los cables de red |
| Organizadores de cable | Mantienen el cableado ordenado y el flujo de aire libre |

El flujo de aire también importa: normalmente los equipos toman aire frío por el frente y expulsan aire caliente por atrás. Los centros de datos separan "pasillo frío" y "pasillo caliente".

## Energía y ambiente en rack

- **PDU:** regleta de rack (básica, medida o conmutada). No es lo mismo que un UPS.
- **UPS:** batería/energía de respaldo para cortes y microcortes; da tiempo a apagar ordenadamente.
- **A+B:** dos alimentaciones independientes (dos PDU, idealmente dos fuentes distintas) para redundancia.
- **Puesta a tierra:** importante para seguridad y reducción de ruido eléctrico.
- **Calor:** revisar ventilación, no tapar ingresos, respetar pasillo frío/caliente cuando exista.

## Dentro del servidor

Un servidor de rack de 1U o 2U contiene los mismos componentes que viste antes, adaptados:

- Placa madre con uno o dos zócalos de CPU y muchas ranuras DIMM.
- Procesadores con muchos núcleos y canales de memoria.
- RAM ECC registrada (RDIMM).
- Discos en bahías frontales, con backplane.
- Ventiladores de alta velocidad en fila, porque el chasis es muy plano.
- Dos fuentes redundantes en la parte trasera.
- Tarjetas PCIe para red, RAID/HBA o aceleradores (por ejemplo, GPU).
- Controlador BMC para gestión remota.

La CPU, la RAM y los buses PCIe trabajan igual que en una PC. Cambia la cantidad, la redundancia y la capacidad de reemplazar piezas sin apagar.
# Adaptadores y artefactos de red

Para un SysAdmin, la red no es solo "Wi-Fi": es cableado, tarjetas, switches, routers y cómo todo eso conecta servicios. Esta sección cubre la **capa física y el rol básico** de cada artefacto.

> Para la ruta de estudio de redes (protocolos, direccionamiento, CCNA) ver [Ruta de estudio de redes](./network/guide.md). Para un laboratorio práctico de red local ver [Redes LAN, Caddy y Tailscale](../workshop/taller_redes_lan_caddy_tailscale-v2.md).

## Adaptador de red (NIC)

Una NIC (*Network Interface Card*, adaptador/tarjeta de red) es el componente que conecta un equipo a una red. Puede venir integrada en la placa madre (onboard) o como tarjeta PCIe/USB.

Qué define una NIC:

- **Velocidad:** 100 Mbps, 1 GbE, 2.5/5/10/25/40/100 GbE (según modelo).
- **Conector/medio:** RJ45 (cobre), SFP/SFP+ (módulo/fibra/DAC), antena (Wi-Fi).
- **Interfaz al equipo:** PCIe (x1/x4/x8), USB, o integrada.
- **MAC address:** identificador único de la interfaz en capa de enlace.
- **Offloads (concepto):** la NIC puede descargar tareas del CPU (checksum, segmentation) para rendimiento.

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

## Cables y conectores

### Par trenzado de cobre (Ethernet)

El más común en LAN. Usa conectores **RJ45**.

| Categoría | Uso típico |
|---|---|
| Cat5e | 1 GbE (hasta 100 m) |
| Cat6 | 1 GbE; 10 GbE en distancias cortas |
| Cat6A | 10 GbE hasta 100 m |
| Cat7/Cat8 | Casos específicos/datacenter (menos comunes en oficina) |

- **UTP/STP:** sin/con blindaje; el blindaje ayuda ante interferencia pero requiere puesta a tierra correcta.
- **Patch cord:** cable flexible para conectar equipo↔patch panel o equipo↔switch.
- **Cableado estructurado:** cableado fijo por paredes/canaletas que termina en rosetas y patch panels.

### Fibra óptica

Usa luz en vez de electricidad. Útil para largas distancias, alta velocidad y aislamiento eléctrico.

- **Multimodo (MM):** distancias cortas/medias dentro de edificio/datacenter.
- **Monomodo (SM):** largas distancias.
- **Conectores comunes:** LC (muy común en SFP), SC.
- **Transceiver SFP/SFP+:** módulo que va en el puerto SFP del switch/NIC (elegís SR/LR/DAC según medio).

### DAC y AOC

- **DAC (Direct Attach Copper):** cable de cobre con SFP+ fijo en puntas; barato y común para conectar switch↔servidor en el mismo rack.
- **AOC:** similar pero por fibra óptica.

## Artefactos de red (qué son y para qué sirven)

| Artefacto | Qué hace | Capa/rol simple |
|---|---|---|
| **Switch** | Conecta dispositivos dentro de una misma red local (LAN) reenviando tramas al puerto correcto | Capa 2 (L2); hay L3 también |
| **Router** | Conecta redes distintas y decide por dónde salir (enrutamiento) | Capa 3 |
| **Access Point (AP)** | Da acceso Wi-Fi a una red cableada | Puente inalámbrico a la LAN |
| **Modem / ONT** | Adapta el enlace del proveedor (ISP) a Ethernet | Enlace WAN/ISP |
| **Firewall (appliance)** | Filtra tráfico entre redes según reglas/políticas | Seguridad de red |
| **Controlador Wi-Fi** | Administra varios APs de forma centralizada | Gestión |
| **Patch panel** | Termina el cableado estructurado en un punto ordenado para parchear a switch | Organización física |

### Switch

Un switch recibe tramas Ethernet y las reenvía por el puerto donde está el destino (aprende MACs). Permite que muchos equipos compartan una LAN sin colisionar como en un hub viejo.

- **No administrable:** "enchufar y listo".
- **Administrable:** VLANs, STP, QoS, port mirroring, LACP, PoE, logs. Es lo normal en entornos serios.
- **PoE (Power over Ethernet):** el switch alimenta dispositivos por el cable UTP (APs, cámaras IP, teléfonos VoIP). Ver potencia/estándar (PoE/PoE+/PoE++).

### Router

Un router une redes diferentes (por ejemplo LAN ↔ Internet) y toma decisiones por IP/rutas. Suele hacer NAT en redes domésticas. En empresas puede ser un equipo dedicado o una función del firewall.

Diferencia rápida: **switch conecta equipos en la misma red; router conecta redes distintas**.

### Access Point

El AP convierte la red cableada en Wi-Fi. No es lo mismo que un "router Wi-Fi" doméstico (que suele incluir router+switch+AP+modem en una caja). En empresas, APs y controlador van separados.

### Modem / ONT

- **Módem cable/DSL:** adapta el medio del ISP.
- **ONT (fibra):** terminal óptico de red; convierte fibra a Ethernet.

### Firewall appliance

Dispositivo (o software dedicado) que controla tráfico entre zonas (LAN/WAN/DMZ) con reglas. Distinto del firewall del [SO](./glosario.md#términos) (host firewall) que corre en cada equipo.

### Patch panel

Panel con puertos RJ45 al frente y terminaciones al dorso donde llega el cableado fijo. Se conecta al switch con patch cords cortos. Ordena, evita dañar el cableado estructurado y facilita cambios.

## Topología física básica (casa/pyme)

```text
Internet/ISP
   |
Modem/ONT
   |
Router/Firewall
   |
Switch (LAN)
  | \  \ 
  |  \  Patch panel -> bocas de pared -> PCs
  |   \
  |    Access Point (Wi-Fi)
  |
Servidor / NAS
```

En un rack, el switch suele ir arriba (ToR), los servidores en el medio y el cableado va a patch panels. La lógica es la misma: enlace WAN, borde (router/firewall), distribución/acceso (switch), endpoints.

## Buenas prácticas de cableado

- Etiquetar ambos extremos (puerto, equipo, VLAN/uso).
- Respetar radio de curvatura; no tensar.
- Medir/usar cables de la longitud correcta.
- Separar energía y datos cuando corresponda.
- Probar cables (tester) ante fallas intermitentes.
- En racks: patch cords cortos, ordenar por colores/función si el equipo lo usa.

## Diagnóstico rápido de red física

1. ¿Link LED encendido en NIC/switch?
2. ¿Cable correcto y bien asentado? ¿probado?
3. ¿Puerto de switch correcto/VLAN correcta? (si es administrable)
4. ¿La NIC aparece en el SO? (`ip link`, `lspci`, `ethtool` en Linux)
5. ¿Velocidad/duplex negociados? (`ethtool`)
6. ¿Hay IP? ¿gateway? ¿DNS? (capa lógica, pero se verifica después de la física)

> Relacionado: [Memtest86+](../tools/memtest.md) y [SystemRescue](../tools/system-rescue.md) para diagnóstico general; para operación de red ver [Ruta de estudio de redes](./network/guide.md).

# Resumen: qué debe poder reconocer un SysAdmin

- Componentes internos: placa madre, CPU, RAM, PSU, discos, GPU, ventiladores.
- Conectores y cables: alimentación, SATA/NVMe, PCIe, USB, video, RJ45/SFP.
- Estado físico: LEDs POST, LEDs de NIC/switch, discos hot-swap, ventilación, polvo.
- Diferencias PC/servidor: redundancia, hot-swap, ECC, BMC, rack.
- Red física: NIC, patch cord, patch panel, switch, router, AP, modem/ONT.
- Criterio de seguridad: ESD, energía, backups antes de intervenir.

## Fuentes consultadas

- HP: [¿Qué es un chipset?](https://www.hp.com/mx-es/shop/tech-takes/como-funciona-una-computadora/que-es-un-chipset)
- HP: [VRM: qué es y cómo funciona](https://www.hp.com/es-es/shop/tech-takes/modulo-regulador-de-voltaje)
- Tom's Hardware: [What Is a MOSFET?](https://www.tomshardware.com/reviews/mosfet-defintion-transistor-pc-motherboard-psu-explained,6343.html)
- Definición.de: [Bobina](https://definicion.de/bobina/)
- Kingston: [¿Qué es la memoria de computadora?](https://www.kingston.com/latam/blog/pc-performance/what-is-computer-memory)
- Crucial: [What is computer memory (RAM)?](https://www.crucial.com/articles/about-memory/support-what-does-computer-memory-do)
- HPE: [¿Qué es un rack de servidores?](https://www.hpe.com/lamerica/es/what-is/server-rack.html)
- FS: [Rack Units explained](https://www.fs.com/blog/rack-units-explained-u-height-and-sizing-guide-4260.html)
- Eaton: [Rack PDU basics](https://www.eaton.com/us/en-us/products/backup-power-ups-surge-it-power-distribution/rack-pdu-basics.html)
- Dell: [iDRAC (BMC) overview](https://www.dell.com/support/kbdoc/en-us/000178115/idrac-overview)
- Intel: [IPMI basics](https://www.intel.com/content/www/us/en/products/docs/servers/ipmi/ipmi-home.html)
- SNIA: [RAID overview](https://www.snia.org/education/what-is-raid)
