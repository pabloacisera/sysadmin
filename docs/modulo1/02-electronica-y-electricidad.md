# Electrónica y electricidad para SysAdmin

Esta lección reúne las bases de electricidad y electrónica necesarias para entender cómo se alimenta y regula una computadora: qué hacen el VRM y la fuente (PSU), cómo trabajan sus componentes y qué reglas de seguridad aplicar antes de tocar hardware. No busca que diseñes circuitos, sino que entiendas qué hace cada etapa y qué síntomas produce cuando falla.

## Metadatos
* **Módulo:** 1 (Fundamentos, hardware, sistemas y operación)
* **Lección:** 02 de 09
* **Relacionados:** [Glosario](../glosario.md#términos), [PSU, VRM, MOSFET](../glosario.md#términos), lección siguiente [03 · Hardware de PC](./03-hardware-pc.md)

> **Navegación del módulo:** ← [01 · Nociones generales de SysAdmin](./01-nociones-generales-sysadmin.md) · [Índice del módulo](./README.md) · [03 · Hardware de PC](./03-hardware-pc.md) →

## Mini base: tensión, corriente, resistencia y potencia

Antes de ver circuitos concretos, conviene tener claro cuatro conceptos básicos (más detalle en el [Glosario](../glosario.md#términos)):

- **Tensión o voltaje (V, voltios):** es la "presión" eléctrica que empuja a las cargas a moverse entre dos puntos. La red eléctrica de la pared entrega una tensión alta (por ejemplo 220 V o 230 V, o 110–120 V según el país) y los componentes internos trabajan con tensiones mucho menores y estables (12 V, 5 V, 3,3 V o ~1,2 V).
- **Corriente (A, amperios):** es la cantidad de carga eléctrica que circula por un conductor en un segundo. A menor tensión para una misma potencia, mayor corriente necesita circular.
- **Resistencia (Ω, ohmios):** es la oposición que ofrece un material o componente al paso de la corriente. Cuando una corriente atraviesa una resistencia, parte de la energía se transforma en calor (de ahí que los cables finos o los contactos flojos se calienten).
- **Potencia (W, watts):** es la energía consumida o entregada por unidad de tiempo. La relación básica es `P = V × I` (potencia = tensión × corriente).

**Ejemplo que conecta todo con el VRM:** una CPU que consume 120 W funcionando a 1,2 V necesita que le lleguen `120 W / 1,2 V = 100 A` de corriente. Por eso la fuente le lleva **12 V** por el conector EPS (donde 120 W son solo ~10 A) y el **[VRM](../glosario.md#términos)** (módulo regulador de voltaje) de la placa madre hace la conversión cerca del procesador, usando bobinas, MOSFET y pistas anchas capaces de manejar esa corriente sin calentarse en exceso.

### Corriente alterna (AC) y corriente continua (DC)

- **Corriente alterna (AC, *Alternating Current*):** cambia de sentido de forma periódica. Es la que distribuye la red eléctrica porque es eficiente de transportar y transformar.
- **Corriente continua (DC, *Direct Current*):** mantiene un sentido constante y una polaridad fija. Es la que usan la CPU, la RAM y los chips, por eso la fuente de la PC tiene que convertir AC en DC.

### Semiconductor y transistor como interruptor

Un **semiconductor** (como el silicio dopado) es un material cuya capacidad de conducir electricidad se puede controlar. Con él se fabrican los **transistores**: interruptores electrónicos sin partes móviles que abren o cierran el paso de corriente según una señal de control aplicada a su terminal de control. El MOSFET que verás en el VRM es un transistor usado como interruptor de potencia; la CPU que verás en la lección 03 contiene miles de millones de transistores miniaturizados trabajando con la misma idea (ver [Cómo se fabrica](./03-hardware-pc.md#cómo-se-fabrica)).

> **Seguridad desde el principio:** trabajar sobre un equipo implica riesgo eléctrico y de descargas electrostáticas ([ESD](../glosario.md#términos)). Antes de intervenir físicamente, leé [Seguridad eléctrica y ESD](#seguridad-eléctrica-y-esd).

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

## Seguridad eléctrica y ESD

- Apagar y desconectar antes de abrir (y descargar energía residual manteniendo power unos segundos con la fuente apagada).
- **ESD (descarga electrostática):** puede dañar componentes sin que se note al instante. Tocar metal del chasis conectado a tierra, trabajar en superficie limpia, evitar alfombras/sintéticos; pulsera antiestática si hay.
- Nunca abrir PSU ni monitores/CRT.
- Cuidado con bordes del chasis y ventiladores.

## Qué debe poder reconocer un SysAdmin en esta capa

- **Rieles y tensiones:** qué llega de la PSU (12 V, 5 V, 3,3 V, 5 VSB) y qué hace el VRM antes de alimentar CPU, RAM o GPU.
- **Síntomas eléctricos:** reinicios bajo carga, apagados repentinos u olor a quemado (sospechar de PSU/conectores) y fallos de [POST](../glosario.md#términos) (autoprueba de encendido) por alimentación inestable.
- **Componentes de potencia a simple vista:** bobinas (*chokes*), MOSFET y capacitores alrededor del zócalo de CPU (etapas/fases del VRM).
- **Capacitores y energía residual:** aunque el equipo esté apagado, los capacitores de la PSU conservan carga peligrosa.
- **Criterio de seguridad:** [ESD](../glosario.md#términos), energía residual y [backups](../glosario.md#términos) (o respaldos verificados) antes de intervenir.

Para ver cómo interviene esta etapa cuando apretás el botón de encendido, seguí con la [etapa eléctrica del proceso de arranque](./03-hardware-pc.md#proceso-de-arranque) en la lección 03.

## Fuentes consultadas

- HP: [VRM: qué es y cómo funciona](https://www.hp.com/es-es/shop/tech-takes/modulo-regulador-de-voltaje)
- Tom's Hardware: [What Is a MOSFET?](https://www.tomshardware.com/reviews/mosfet-defintion-transistor-pc-motherboard-psu-explained,6343.html)
- Definición.de: [Bobina](https://definicion.de/bobina/)

---

**Navegación:** [← 01 · Nociones generales de SysAdmin](./01-nociones-generales-sysadmin.md) · [Índice del módulo](./README.md) · [03 · Hardware de PC →](./03-hardware-pc.md)
