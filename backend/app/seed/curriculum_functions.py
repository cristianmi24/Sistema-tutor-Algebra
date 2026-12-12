"""Módulo 4. Pensamiento variacional y funcional."""

from app.seed.curriculum import Item as Q
from app.seed.curriculum import Lesson

TITLE = "Pensamiento variacional y funcional"
RELATION = "Relación y cambio"

LESSONS = (
    Lesson(
        "Cantidades constantes y variables",
        "Reconocer qué cantidad se conserva al variar otra.",
        RELATION,
        "Distingue el parámetro fijo de los valores que dependen de las unidades.",
        Q(
            "Una bicicleta cuesta 5 fichas de retiro y 2 por hora. Si la alquilas más tiempo, ¿qué cantidades cambian?",
            terms=(7, 9, 11),
        ),
        "Lo constante conserva su valor en la situación. Lo variable admite distintos valores. Un precio por hora puede permanecer fijo aunque cambien las horas y el costo total.",
        (
            "Un salón cobra 6 fichas de reserva y 3 por persona.",
            "La reserva es 6 tanto con una persona como con cuatro.",
            "La parte por personas pasa de 3 a 12.",
            "El total con cuatro personas es 6 + 12 = 18.",
        ),
        Q("¿Cuántas fichas se pagan de reserva aun con cero personas?", 6),
        (
            Q("Cobran 14 de base y 2 por día. ¿Cuál es el cargo fijo?", 14),
            Q(
                "Un ascensor comienza en el piso 2 y sube 3 por parada. Con dos paradas está en el 8. ¿Qué número representa el inicio?",
                2,
            ),
            Q("Una impresora usa 4 grapas de ajuste y 3 por folleto. Escribe el total para n folletos.", "3*n+4"),
            Q("Si aumentan las personas de una fila y cada boleto vale lo mismo, explica qué varía y qué permanece."),
            Q(
                "Una familia aportó 11 fichas iniciales y agrega 9 por semana. Completa el saldo.",
                "9*n+11",
                positions=(0, 1, 4),
            ),
        ),
        (
            Q(
                "Un vehículo tiene 4 ruedas y puede transportar distintas cantidades de cajas. ¿Cuántas ruedas es la constante?",
                4,
            ),
            Q("Una ruta cobra 10 de salida y 3 por kilómetro. ¿Qué parte se paga aun a distancia 0?", 10),
            Q("Se pagan 6 fichas fijas y 5 por turno. ¿Cuánto cambia el costo de 2 a 7 turnos?", 25),
            Q("Dos servicios valen 6 + 2n y 11 + 2n. ¿Cuál es la diferencia de costo para cualquier n?", 5),
            Q(
                "Una cisterna conserva 15 litros como reserva y recibe 8 por balde. Modela el volumen con n baldes y explica la reserva.",
                "15+8*n",
            ),
        ),
        "Compara dos entradas. Enumera qué números cambiaron y cuáles aparecen en los dos cálculos.",
    ),
    Lesson(
        "Relaciones de dependencia",
        "Identificar entrada y salida de una regla.",
        RELATION,
        "Describe cómo una entrada determina un resultado bajo condiciones fijas.",
        Q(
            "En una papelería cobran por hojas impresas. Si 1, 2 y 3 hojas valen 3, 6 y 9 fichas, ¿qué dato debes saber para hallar el costo?",
            terms=(3, 6, 9),
        ),
        "Una salida depende de una entrada cuando la regla permite determinarla a partir de esa entrada. En una máquina con regla fija, la misma entrada siempre produce la misma salida.",
        (
            "Una máquina suma 2 a cada entrada y luego duplica.",
            "Con entrada 3, primero obtengo 5.",
            "Después duplico 5 y la salida es 10.",
            "Con entrada n escribo 2(n + 2). El orden de operaciones importa.",
        ),
        Q("¿Qué salida produce la máquina con entrada 6?", 16),
        (
            Q("Cada turno entrega 4 pases. ¿Cuántos pases entrega la máquina si se ingresan 5 turnos?", 20),
            Q("La máquina resta 3 y luego triplica. Si antes de triplicar obtuvo 5, ¿qué entrada usó?", 8),
            Q("Escribe la regla de una máquina que duplica la entrada y luego agrega 9.", "2*n+9"),
            Q("Explica por qué «calzado de un estudiante» no permite determinar su estatura de forma única."),
            Q(
                "Una pulsera requiere 12 cuentas por tramo, más una de cierre. Completa la salida de la máquina.",
                "12*n+1",
                positions=(0, 3, 9),
            ),
        ),
        (
            Q("Una máquina multiplica por 5. Si se ingresa 7, ¿qué sale?", 35),
            Q("Si cada caja contiene 9 unidades, ¿cuántas cajas causan una salida de 81 unidades?", 9),
            Q("La máquina triplica la entrada y le quita 8. Escribe su regla.", "3*n-8"),
            Q(
                "Una máquina devuelve 14 con entrada 5 y 20 con entrada 7. Si suma siempre 3 más por unidad de entrada, ¿cuál será su salida para 9?",
                26,
            ),
            Q(
                "Para ahorrar, Carmen duplica cada aporte y luego lo suma a 35 fichas previas. Modela el saldo en función del aporte n.",
                "35+2*n",
            ),
        ),
        "Prueba un valor de entrada y escribe cada operación en el orden en que ocurre.",
    ),
    Lesson(
        "Variación y covariación",
        "Comparar los cambios de dos cantidades relacionadas.",
        RELATION,
        "Predice un cambio de salida a partir de un cambio de entrada.",
        Q(
            "Cada cubeta añade 6 litros al depósito. Al pasar de 2 a 5 cubetas, ¿qué dos cambios puedes describir?",
            terms=(6, 12, 18),
        ),
        "La covariación describe cómo cambian dos cantidades juntas. En una relación con aumento fijo, puedes multiplicar el cambio de la entrada por el aumento por unidad para hallar el cambio de la salida.",
        (
            "Una puerta da 4 accesos nuevos por cada llave que se entrega.",
            "Entregar 3 llaves más aumenta la entrada en 3.",
            "La salida aumenta en 3 × 4 = 12 accesos.",
            "Cualquier cantidad fija previa se conserva al calcular el cambio.",
        ),
        Q("Si se entregan 6 llaves adicionales, ¿cuánto aumenta la capacidad?", 24),
        (
            Q("Se ganan 5 puntos por ficha. Si llegan 3 fichas más, ¿cuántos puntos se suman?", 15),
            Q(
                "Un cobro cambia de 19 a 37 cuando el tiempo aumenta 3 horas. ¿Cuánto aumenta por hora si la tasa es fija?",
                6,
            ),
            Q(
                "Una escalera pierde 2 peldaños por segmento que se retira. ¿Cuántos peldaños pierde si salen 7 segmentos?",
                14,
            ),
            Q("Explica por qué, al comparar dos costos de 8 + 3n, el cargo fijo de 8 se elimina de la diferencia."),
            Q(
                "En una jornada, el termómetro baja 2 grados cada hora. ¿Cuál es la variación con signo al cabo de 6 horas?",
                -12,
            ),
        ),
        (
            Q("Por cada metro de avance el contador añade 9. ¿Cuánto cambia al avanzar 4 metros?", 36),
            Q("El costo sube de 30 a 49 al pasar de 2 a 3 viajes. ¿Cuál fue el cambio de costo?", 19),
            Q(
                "Un depósito comienza con 17 litros y aumenta 6 por cajón. Completa los volúmenes.",
                "17+6*n",
                positions=(0, 3, 5),
            ),
            Q(
                "Un pasillo pierde 5 cm de espacio por cada caja añadida. ¿Cuál es el cambio total al añadir 3 y luego retirar una?",
                -10,
            ),
            Q(
                "Un mural aumenta de 28 a 52 fichas al poner cuatro franjas idénticas más. ¿Cuántas fichas agregaría con otras nueve franjas?",
                54,
            ),
        ),
        "Calcula por separado cuánto cambió la entrada y cuánto cambia la salida por una unidad.",
    ),
    Lesson(
        "Representaciones mediante tablas y gráficas",
        "Vincular las filas de una tabla con puntos del plano.",
        RELATION,
        "Lee entradas y salidas como coordenadas y diferencia sus cambios.",
        Q(
            "Un puesto vende (1, 4), (2, 8) y (3, 12) donde el primer número son paquetes. ¿Cómo ubicarías esos tres pares en un plano?",
            terms=(4, 8, 12),
        ),
        "En una gráfica de entrada y salida, la entrada se ubica en el eje horizontal y la salida en el vertical. Cada par de la tabla produce un punto. En situaciones de conteo, los puntos pueden estar separados porque solo se admiten entradas enteras.",
        (
            "Las cajas cuestan 5 fichas por unidad. La fila para 2 cajas dice (2, 10).",
            "Busco 2 a la derecha sobre el eje horizontal.",
            "Subo hasta 10 en el eje vertical.",
            "El punto queda en (2, 10). Para tres cajas subo 5 unidades más.",
        ),
        Q("En el punto (5, 25) del ejemplo, ¿qué número se ubica horizontalmente?", 5),
        (
            Q("Un punto es (7, 13). ¿Cuál es su coordenada vertical?", 13),
            Q("La tabla para la gráfica usa 2n + 5. Completa las salidas.", "2*n+5", positions=(0, 2, 4)),
            Q("El punto (5, 9) se desplaza 2 a la derecha y 4 hacia arriba. ¿Cuál será su altura?", 13),
            Q("Explica por qué (2, 10) y (10, 2) suelen representar dos situaciones distintas."),
            Q(
                "En un gráfico de jugos, n es el número de jarras y la salida los vasos, 6 por jarra. Completa tres coordenadas.",
                "6*n",
                positions=(1, 3, 7),
            ),
        ),
        (
            Q("Según la convención del plano, ¿qué coordenada del punto (4, 27) representa la salida?", 27),
            Q("La gráfica pasa por (2, 14) y (5, 23). ¿Cuánto aumenta la altura entre los puntos?", 9),
            Q(
                "Un gráfico de canastas sigue 7n + 2. Completa las alturas para los puntos dados.",
                "7*n+2",
                positions=(0, 3, 5),
            ),
            Q("Entre (2, 13) y (6, 29) el cambio por unidad es fijo. ¿Qué altura corresponde a n = 4?", 21),
            Q(
                "Una ruta registra en la gráfica las vueltas completas y la distancia, 11 por vuelta. Completa los pares y explica por qué se dibujan puntos aislados.",
                "11*n",
                positions=(0, 2, 4),
            ),
        ),
        "Señala primero el eje horizontal. Lee los pares en el orden entrada, salida.",
    ),
    Lesson(
        "Relaciones lineales sencillas y relaciones afines",
        "Distinguir una relación proporcional de una afín con valor inicial no nulo.",
        RELATION,
        "Identifica el valor inicial y la tasa de cambio de cada relación.",
        Q(
            "Un plan cobra 4 fichas por hora. Otro cobra 4 por hora y 8 de inicio. ¿Qué tienen en común y en qué se distinguen?",
            terms=(8, 12, 16),
        ),
        "Las relaciones afines tienen tasa fija: a·n + b. Cuando b es cero, la salida es proporcional a la entrada y el gráfico pasa por el origen. Usamos «lineal» para ese caso proporcional.",
        (
            "Una fotocopia cuesta 3 fichas y el envío de las hojas cuesta 5 fichas.",
            "Sin envío, el costo del papel es 3n y con n = 0 vale cero.",
            "Con envío, el costo es 3n + 5 y con n = 0 vale 5.",
            "Las dos relaciones crecen 3 por unidad, pero sus valores iniciales son diferentes.",
        ),
        Q("¿En cuánto se separan las dos relaciones de costo para cualquier n?", 5),
        (
            Q("En 9n, ¿cuál es el valor de la salida al evaluar con n = 0?", 0),
            Q("Completa la tasa de cambio de 6n + 17. ¿Cuánto aumenta por unidad?", 6),
            Q("Escribe la relación que parte de 12 y sube de 5 en 5 al aumentar n.", "5*n+12"),
            Q(
                "Explica por qué el hecho de que dos gráficas parezcan rectas no alcanza para afirmar que ambas pasan por el origen."
            ),
            Q(
                "Un taller cobra 13 por cada objeto, sin cuota inicial. Completa la tabla para objetos devueltos.",
                "13*n",
                positions=(0, 2, 7),
            ),
        ),
        (
            Q("En 17 + 4n, ¿cuál es el valor inicial?", 17),
            Q("Entre 5n y 5n + 1, ¿cuánto se separan las salidas para una misma entrada?", 1),
            Q("Un plan aumenta 7 fichas por día y parte de 16. Escribe su relación.", "7*n+16"),
            Q("Una regla afín pasa por (0, 7) y (3, 25). ¿Cuál es su tasa por unidad?", 6),
            Q(
                "La membresía vale 21 fichas y cuesta 3 por visita. Otra opción cuesta 6 por visita desde el comienzo. ¿Para cuántas visitas se igualan?",
                7,
            ),
        ),
        "Prueba la entrada 0 para hallar el valor inicial. Luego compara dos entradas seguidas.",
    ),
)

ASSESSMENT = (
    (
        1,
        "Comprensión",
        1,
        Q(
            "Una rifa paga 14 de papelería y 2 por boleta. ¿Cuánto paga por papelería aunque emita otra cantidad de boletas?",
            14,
        ),
    ),
    (
        2,
        "Comprensión",
        1,
        Q("Una salida depende de multiplicar la entrada por 2 y sumar 7. ¿Cuánto resulta con entrada 0?", 7),
    ),
    (
        3,
        "Comprensión",
        1,
        Q("En un recorrido, la distancia aumenta 12 por cada vuelta. ¿Cuánto se incrementa con 2 vueltas más?", 24),
    ),
    (4, "Reconocimiento", 1, Q("En el punto (6, 31), ¿cuál es el valor leído sobre el eje horizontal?", 6)),
    (5, "Reconocimiento", 1, Q("En la relación 4n + 13, ¿a qué altura corta la gráfica el eje vertical?", 13)),
    (
        1,
        "Reconocimiento",
        2,
        Q(
            "El total de un pedido vale 20 + 8n. ¿Cuántas fichas del total con n = 4 corresponden únicamente a lo que varía?",
            32,
        ),
    ),
    (
        2,
        "Aplicación",
        2,
        Q("Una máquina suma 4, luego multiplica por 5. Escribe su salida para una entrada n.", "5*(n+4)"),
    ),
    (3, "Aplicación", 2, Q("El total es 16 + 9n. ¿Cuánto cambia cuando la entrada pasa de 7 a 15?", 72)),
    (
        4,
        "Aplicación",
        2,
        Q("Llena los valores verticales de la gráfica que sigue 5n + 3.", "5*n+3", positions=(1, 4, 12)),
    ),
    (
        5,
        "Razonamiento",
        2,
        Q("Una relación proporcional pasa por el punto (9, 36). ¿Cuál es el valor para n = 12?", 48),
    ),
    (
        1,
        "Razonamiento",
        3,
        Q(
            "Una cinta pierde 6 centímetros por corte y después de tres cortes mide 32. ¿Cuánto medía originalmente?",
            50,
        ),
    ),
    (
        2,
        "Razonamiento",
        3,
        Q(
            "La salida de una máquina es 4(n − 2). Si primero duplicas la salida con entrada 6, ¿qué nueva entrada produciría esa salida duplicada?",
            10,
        ),
    ),
    (
        3,
        "Transferencia",
        3,
        Q(
            "Un depósito recibe 5 litros por minuto mientras pierde 2 por evaporación. Si la entrada del tiempo pasa de 8 a 18 minutos, ¿cuál es la ganancia neta entre esos momentos?",
            30,
        ),
    ),
    (
        4,
        "Transferencia",
        3,
        Q(
            "Los puntos (2, 13) y (6, 29) describen un costo afín de materiales. Construye los valores para otros tres pedidos.",
            "4*n+5",
            positions=(0, 8, 10),
        ),
    ),
    (
        5,
        "Transferencia",
        3,
        Q(
            "Un taller A cobra 4n + 21 y un taller B cobra 7n por n piezas. ¿Cuántas piezas hacen que se igualen los costos?",
            7,
        ),
    ),
)
