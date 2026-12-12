"""Módulo 3. Relaciones entre posición y término."""

from app.seed.curriculum import Item, Lesson

TITLE = "Relaciones entre posición y término"

LESSONS = (
    Lesson(
        "Posición y valor de un término",
        "Usar una posición para hallar un valor y viceversa cuando la relación lo permite.",
        "Relación y cambio",
        "Distingue el número de grupos de la cantidad de elementos.",
        Item(
            "Los primeros tres paquetes tienen 4, 8 y 12 pegatinas porque cada número de paquete indica cuántas tiras de 4 contiene. ¿Qué relación hay entre el lugar y la cantidad?",
            terms=(4, 8, 12),
        ),
        "Una relación entre posición y valor usa el lugar como entrada. En una secuencia de múltiplos, el valor se obtiene con una multiplicación. Para buscar la posición desde el valor, puedes invertir esa operación si el valor pertenece a la lista.",
        (
            "Una tienda arma cajas de 6 objetos por capa. La caja del lugar 1 tiene una capa.",
            "La caja del lugar 4 tiene cuatro capas: 6 × 4 = 24 objetos.",
            "Si cuento 42 objetos, divido 42 entre 6 y obtengo 7 capas.",
            "Entonces 42 es el valor del término de posición 7.",
        ),
        Item("¿Cuántas capas tiene una caja de 54 objetos en el ejemplo?", 9),
        (
            Item("Cada caja de posición n guarda n bolsas de 7 fichas. ¿Cuántas fichas guarda la posición 6?", 42),
            Item(
                "Completa la posición faltante: en el puesto n hay 8 cajas por cada unidad de n. ¿En qué puesto hay 56 cajas?",
                7,
            ),
            Item("Un salón coloca 5 sillas por mesa. Escribe una expresión con n para n mesas.", "5*n"),
            Item(
                "Dos personas hablan del «término 30». Una se refiere al lugar 30 y otra al valor 30. Explica con una secuencia de pares cómo podrían señalar lugares distintos."
            ),
            Item(
                "El número de metros corresponde a la cantidad de tramos de 9 metros. ¿Cuántos tramos completos representan 81 metros?",
                9,
            ),
        ),
        (
            Item(
                "En la lista de múltiplos positivos de 11, ¿qué posición tiene el número que resulta de multiplicar 11 por 6?",
                6,
            ),
            Item("En el piso n de una maqueta hay 4n ventanas. ¿Cuántas corresponden al piso 9?", 36),
            Item("Escribe una expresión en n para el total de 6 botellas en cada una de n canastas.", "6*n"),
            Item(
                "Cada módulo de un estante guarda 7 libros. En el primer lugar hay un módulo, en el segundo hay dos y así sucesivamente. ¿Cuánto vale el término cinco lugares después del término que vale 21?",
                56,
            ),
            Item(
                "Un ciclista completa vueltas de 13 km. Si el registro se anota al terminar cada vuelta, ¿en qué posición aparece su registro de 91 km?",
                7,
            ),
        ),
        "Di en voz alta qué cuenta la entrada y qué mide el resultado. Comprueba las unidades.",
    ),
    Lesson(
        "Organización de información mediante tablas",
        "Representar pares de posición y cantidad en una tabla.",
        "Relación y cambio",
        "Completa pares respetando la correspondencia entre filas y columnas.",
        Item(
            "El puesto de jugos registra parejas (vasos, mangos): (1, 3), (2, 6), (3, 9). ¿Cómo ordenarías el registro para que nadie confunda vasos con mangos?",
            terms=(3, 6, 9),
        ),
        "Una tabla de correspondencia mantiene juntas dos cantidades relacionadas. Escribe un nombre y una unidad en cada columna. Las filas son independientes: siempre calcula la salida a partir de la entrada de su fila.",
        (
            "Una entrada cuesta 4 fichas y cada recorrido 3 fichas.",
            "Con cero recorridos se pagan 4 fichas.",
            "Con uno se pagan 7 fichas. Con dos se pagan 10.",
            "La fila para 6 recorridos contiene el par (6, 22), porque 4 + 3 × 6 = 22.",
        ),
        Item("Completa las filas para 3 y 5 recorridos del ejemplo.", "3*n+4", positions=(3, 5)),
        (
            Item("El par (4, 18) registra 4 cajas y 18 lapiceros. ¿Qué número pertenece a la columna «lapiceros»?", 18),
            Item("Completa la tabla de n bandejas de 6 cojines cada una.", "6*n", positions=(1, 5, 8)),
            Item(
                "Cada grupo recoge 5 semillas y la mesa ya tiene 4. Completa los totales en las posiciones dadas.",
                "5*n+4",
                positions=(0, 3, 7),
            ),
            Item(
                "Ana llena la tabla sumando 4 a la fila anterior aunque las posiciones que aparecen son 2, 4 y 10. Explica qué necesita comprobar antes de usar esa estrategia."
            ),
            Item(
                "Completa la tabla de costo de n carteles si cada cartel cuesta 7 créditos y el envío completo cuesta 3.",
                "7*n+3",
                positions=(2, 6, 9),
            ),
        ),
        (
            Item(
                "Para 7 paquetes se registran 14 tiras. Si la primera columna dice «paquetes», ¿qué entrada va en esa columna?",
                7,
            ),
            Item(
                "La mesa recibe 3 velas por plato y dispone de una vela extra. Completa la cantidad total para los números de platos indicados.",
                "3*n+1",
                positions=(1, 4),
            ),
            Item(
                "Un puesto da 4 puntos por turno y 6 de bienvenida. Completa los valores en posiciones no consecutivas.",
                "4*n+6",
                positions=(0, 2, 11),
            ),
            Item(
                "Con 6 pisos hay 23 macetas y con 8 pisos hay 29. Se agregan las mismas macetas por piso. ¿Cuánto debe aumentar la salida de la fila 6 a la 11?",
                15,
            ),
            Item(
                "Una caminata incluye 2 km iniciales antes de las vueltas. Cada vuelta agrega 5 km. Completa la tabla y explica qué cifra se mantiene fija.",
                "5*n+2",
                positions=(0, 3, 6),
            ),
        ),
        "Cubre las demás filas. Calcula la salida de cada fila con su propia entrada.",
    ),
    Lesson(
        "Relaciones entre posición y cantidad",
        "Explicar una cantidad a partir de una parte por posición y una parte fija.",
        "Generalización",
        "Relaciona cada parte de la expresión con la situación.",
        Item(
            "Las mesas se forman añadiendo soportes. Cada mesa ocupa 4 soportes y la fila tiene otros 2 en los extremos. ¿Cómo harías una cuenta para cualquier fila?",
            terms=(6, 10, 14),
        ),
        "En una relación como a × n + b, a indica lo que aporta cada grupo, n cuenta los grupos y b añade lo que aparece una sola vez. La relación explica todo el patrón cuando su estructura confirma que esas partes se mantienen.",
        (
            "Una tarima usa tres soportes por sección y un soporte de refuerzo en total.",
            "Con cuatro secciones cuento primero 3 × 4 soportes.",
            "Después agrego el soporte de refuerzo, que no depende de las secciones.",
            "Queda 3n + 1 para n secciones. Con cuatro secciones vale 13.",
        ),
        Item("¿Cuántos soportes aporta la parte que depende de n cuando hay cinco secciones?", 15),
        (
            Item("La regla es 8n + 3. ¿Cuánto aporta cada unidad adicional de n?", 8),
            Item(
                "Una persona escribe 4n para describir cuatro cintas por rama y dos en todo el árbol. Completa la expresión con la parte que falta.",
                "4*n+2",
            ),
            Item(
                "Una actividad prepara 7 tarjetas por participante y 3 para el equipo facilitador. Expresa el total en n.",
                "7*n+3",
            ),
            Item("Compara 3n + 7 y 7n + 3. Usando dos valores de n, explica si representan siempre la misma relación."),
            Item("Una salida cuesta 10 fichas fijas y 6 por persona. Encuentra el costo con 8 personas.", 58),
        ),
        (
            Item("Un letrero tiene 6n + 9 luces. ¿Cuántas hay aun cuando n vale 0?", 9),
            Item(
                "Una fila de figuras tiene 2 fichas al inicio y se añade una sección de 9 por cada posición. ¿Cuál expresión describe el total en n?",
                "9*n+2",
            ),
            Item("El costo de n páginas es 3n más un cargo fijo de 5. ¿Qué valor corresponde a 12 páginas?", 41),
            Item(
                "En dos talleres, el primero usa 9n + 1 piezas y el segundo 7n + 9. ¿Para cuántos talleres realizados n coinciden ambos totales?",
                4,
            ),
            Item(
                "Un bote de n cajones usa 4 pernos por cajón y 11 pernos para el armazón. Escribe la expresión y explica cuál parte corresponde al armazón.",
                "4*n+11",
            ),
        ),
        "Separa los objetos por grupo de los que aparecen una sola vez. Cuenta ambos conjuntos.",
    ),
    Lesson(
        "Predicción de términos cercanos y lejanos",
        "Elegir una estrategia eficiente según la posición pedida.",
        "Generalización",
        "Predice términos cercanos por saltos y lejanos mediante un cálculo directo.",
        Item(
            "En el parque se ponen 2 canecas la primera semana y 3 más con cada semana. ¿Cómo cambiaría tu estrategia si te piden saber la cantidad de la semana 100?",
            terms=(2, 5, 8),
        ),
        "Para un término cercano, repetir uno o dos saltos suele ser cómodo. Para un término lejano, calcula de una vez todos los saltos desde una posición conocida. Desde la posición 1 hasta la n ocurren n − 1 saltos.",
        (
            "Una hilera tiene 7 luces en la primera sección acumulada. Cada sección nueva agrega 4.",
            "Para ir a la segunda sección sumo 4 una vez y obtengo 11.",
            "Para ir a la sección 40 desde la primera cuento 39 saltos.",
            "Calculo 7 + 4 × 39 = 163 luces sin elaborar toda la lista.",
        ),
        Item("¿Cuántos saltos hay de la posición 3 a la 40?", 37),
        (
            Item("Una secuencia comienza en 4 y aumenta 3 por término. ¿Cuántos saltos hay hasta la posición 15?", 14),
            Item("La posición 10 vale 45 y el aumento es de 4 por paso. Completa la posición 12.", 53),
            Item("Parte de 13, suma 7 cada vez y halla directamente la posición 50.", 356),
            Item(
                "Maia usa 6 + 2 × 19 para el término 20. Omar usa 6 + 2 × 20. Si se parte de 6 y se agrega 2, explica cuál cuenta los saltos correctamente."
            ),
            Item(
                "Una cuadrilla marca la primera planta a 2 metros de la entrada y luego una cada 5 metros. ¿Dónde está la marca 120?",
                597,
            ),
        ),
        (
            Item("¿Cuántos saltos enteros separan las posiciones 14 y 50?", 36),
            Item("Una lista añade 9 por paso y el término 21 vale 190. ¿Cuánto vale el término 23?", 208),
            Item("El primer valor es 28 y luego se suman 8 por paso. ¿Cuánto vale el término 83?", 684),
            Item(
                "Una secuencia crece de 7 en 7 y tiene el valor 106 en la posición 16. ¿Qué valor tuvo en la posición 4?",
                22,
            ),
            Item(
                "Un equipo abre 5 cupos en la primera jornada y agrega 3 por jornada. ¿Cuántos cupos acumulados ha abierto al llegar a la jornada 250? Explica el cálculo directo.",
                752,
            ),
        ),
        "Marca la salida y la llegada en una recta de posiciones. Cuenta la distancia entre ellas.",
    ),
    Lesson(
        "Reglas recursivas y reglas explícitas",
        "Distinguir la construcción paso a paso del cálculo directo a partir de n.",
        "Simbolización y lenguaje algebraico",
        "Transforma una regla de salto fijo en una expresión de posición.",
        Item(
            "En una pantalla aparece 3, 8, 13, 18. El marcador añade cinco por turno. ¿Podrías hallar el turno 200 sin conocer el resultado del 199?",
            terms=(3, 8, 13, 18),
        ),
        "Una regla recursiva indica la cantidad inicial y cómo producir la siguiente usando la anterior. Una regla explícita calcula una posición usando su número. Con un salto fijo d y primer término a, una forma explícita es a + d(n − 1).",
        (
            "Se inicia con 10 piezas y se agregan 6 por etapa.",
            "Recursivamente, sumo 6 a lo que ya hay: 10, 16, 22.",
            "De forma explícita, uso 10 + 6(n − 1), porque n − 1 es el número de aumentos.",
            "Al poner n = 3 recupero 22. Las dos instrucciones describen el mismo crecimiento.",
        ),
        Item("¿Cuál es el valor de la posición 5 con la regla explícita del ejemplo?", 34),
        (
            Item("La regla recursiva empieza en 21 y luego quita 3. ¿Cuál es su término inicial?", 21),
            Item(
                "Una estudiante escribió 4 + 7 × __ para la posición 10. La regla empieza con 4 y suma 7 en cada paso. ¿Qué número completa su expresión?",
                9,
            ),
            Item("Escribe una regla explícita si el primer valor es 8 y el salto es 5.", "8+5*(n-1)"),
            Item(
                "Explica cómo reconstruir la regla recursiva al mirar la expresión 9 + 4(n − 1). ¿Dónde lees el primer valor y dónde, el salto?"
            ),
            Item(
                "Una planta mide 12 cm al llegar al aula y aumenta 2 cm en cada control siguiente. Escribe la expresión si el control de llegada ocupa la posición 1.",
                "12+2*(n-1)",
            ),
        ),
        (
            Item(
                "Si conoces la expresión 2 + 11(n − 1), ¿cuántos términos previos necesitas calcular para hallar con ella la posición 56?",
                0,
            ),
            Item("Una regla explícita es 4 + 8(n − 1). Indica el salto fijo de la regla recursiva equivalente.", 8),
            Item(
                "El término inicial es 16. Se quitan 4 en cada paso. ¿Cuál expresión representa el lugar n?",
                "16-4*(n-1)",
            ),
            Item(
                "Una cinta tiene regla 3n + 2. Otra empieza con 5 y añade 3 de una posición a la siguiente. ¿Cuál es el valor común de sus términos en la posición 34?",
                104,
            ),
            Item(
                "Un plan de ahorro registra 20 fichas iniciales en el mes 1 y deposita 15 cada nuevo mes. Escribe la regla para el saldo del mes n y justifica el índice.",
                "20+15*(n-1)",
            ),
        ),
        "Para traducir, encuentra el valor inicial y cuenta cuántas veces se aplica el cambio.",
    ),
)

ASSESSMENT = (
    (
        1,
        "Comprensión",
        1,
        Item("Un paquete de posición 8 tiene un valor de 48. ¿Cuál de los dos números es la entrada?", 8),
    ),
    (
        2,
        "Comprensión",
        1,
        Item(
            "En una tabla, la primera columna cuenta bancos y la segunda cuenta puestos. La fila para 3 bancos tiene 15 puestos. ¿Qué número queda en la segunda columna?",
            15,
        ),
    ),
    (3, "Comprensión", 1, Item("En la regla 5n + 6, ¿qué cantidad se añade una sola vez?", 6)),
    (4, "Reconocimiento", 1, Item("Para calcular la posición 11 desde la 1, ¿cuántos intervalos recorres?", 10)),
    (
        5,
        "Reconocimiento",
        1,
        Item("La regla explícita 12 + 9(n − 1) permite leer a simple vista el salto. ¿Cuál es?", 9),
    ),
    (
        1,
        "Reconocimiento",
        2,
        Item("Si cada unidad de posición aporta 12 fichas, ¿en qué posición aparece el valor 132?", 11),
    ),
    (
        2,
        "Aplicación",
        2,
        Item(
            "Llena las cantidades para n sillas si cada silla necesita 5 tornillos y se compran 4 tornillos de reserva.",
            "5*n+4",
            positions=(2, 10, 13),
        ),
    ),
    (
        3,
        "Aplicación",
        2,
        Item(
            "Un mural tiene 10 baldosas en cada fila y 7 en el borde fijo. Escribe una expresión para n filas.",
            "10*n+7",
        ),
    ),
    (
        4,
        "Aplicación",
        2,
        Item("Una secuencia empieza en 18 y avanza de 13 en 13. Calcula el término de posición 26.", 343),
    ),
    (
        5,
        "Razonamiento",
        2,
        Item("Empieza con 14 y agrega seis por posición. Escribe una fórmula directa utilizando n.", "14+6*(n-1)"),
    ),
    (
        1,
        "Razonamiento",
        3,
        Item(
            "En el lugar n de una plaza hay 15n losetas. Entre el lugar de 60 losetas y el de 135, ¿cuántos pasos hay?",
            5,
        ),
    ),
    (
        2,
        "Razonamiento",
        3,
        Item(
            "La tabla muestra 12 objetos para una entrada de 2 y 24 para una entrada de 5. Si el incremento por unidad de entrada es fijo, completa las filas restantes.",
            "4*n+4",
            positions=(0, 7, 20),
        ),
    ),
    (
        3,
        "Transferencia",
        3,
        Item(
            "Se cobran 17 créditos de inscripción y 8 por partido. Escribe una expresión para n partidos y relaciona el término fijo con el cobro.",
            "8*n+17",
        ),
    ),
    (
        4,
        "Transferencia",
        3,
        Item(
            "La fila 5 de una huerta tiene 46 plantas. Cada fila nueva tiene 6 más que la anterior. ¿Cuántas plantas hay en la fila 75?",
            466,
        ),
    ),
    (
        5,
        "Transferencia",
        3,
        Item(
            "Los registros mensuales parten de 84 litros al inicio del mes 1. Quedan 4 litros menos al iniciar cada nuevo mes. Escribe la regla directa para n, mientras queden litros.",
            "84-4*(n-1)",
        ),
    ),
)
