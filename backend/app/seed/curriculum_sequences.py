"""Módulo 2. Secuencias numéricas y figurativas."""

from app.seed.curriculum import Item, Lesson

TITLE = "Secuencias numéricas y figurativas"

LESSONS = (
    Lesson(
        "Concepto de secuencia y término",
        "Distinguir el lugar de un término del valor que aparece en él.",
        "Relación y cambio",
        "Lee y organiza términos usando su posición como etiqueta.",
        Item(
            "En una taquilla se anotan las entradas vendidas cada día: 8, 5, 11 en ese orden. ¿Qué diferencia hay entre decir «el tercer día» y decir «once entradas»?",
            terms=(8, 5, 11),
        ),
        "Una secuencia es una lista ordenada. A cada elemento lo llamamos término. Su posición dice en qué lugar aparece. Su valor dice qué contiene. Dos posiciones distintas pueden tener el mismo valor.",
        (
            "Cuatro estudiantes entregaron 7, 2, 7 y 9 fichas por turno.",
            "Escribo arriba las posiciones 1, 2, 3, 4 y abajo los valores 7, 2, 7, 9.",
            "El 7 se lee tanto en la posición 1 como en la 3. El turno permite distinguir los registros.",
            "El cuarto término vale 9. Si intercambio los turnos 2 y 4 obtengo otra secuencia.",
        ),
        Item(
            "En el ejemplo, ¿cuál es la segunda posición en la que se recoge el mismo número de fichas que en la primera?",
            3,
        ),
        (
            Item("En 24, 12, 20, 24, ¿qué valor tiene el segundo término?", 12),
            Item(
                "Completa el registro: si los valores por orden de llegada fueron 9, 1, 4, 7 y 5, ¿qué valor lleva la fila posición 4?",
                7,
            ),
            Item(
                "Copia en orden los conteos 32, 19, 24 y 16, pero mueve el último al primer lugar sin cambiar el orden de los otros. ¿Qué queda de segundo?",
                32,
            ),
            Item("Lina señala el 5 en la lista 5, 8, 2 y dice «está en quinta posición». Explica la confusión."),
            Item(
                "En seis mediciones ordenadas se registraron 10, 9, 10, 12, 8 y 10. ¿Cuál es la última posición en la que aparece el valor 10?",
                6,
            ),
        ),
        (
            Item("Una lista inicia en la posición 1. Si su tercer término vale 22, ¿qué número indica su posición?", 3),
            Item("Una carrera tiene registros de 13, 11, 18 y 11 segundos. ¿En qué posición aparece 18?", 3),
            Item(
                "En un inventario de 3 objetos, el primero mide 7, el segundo 10 y el tercero 4. Si se leen de atrás hacia adelante, ¿qué valor ocupa la última posición?",
                7,
            ),
            Item(
                "En 15, 17, 15, 21, 15, el primer 15 cambia de lugar con el último término que no vale 15. ¿En qué posición acaba ese primer 15?",
                4,
            ),
            Item(
                "Una bitácora guarda a diario las mediciones 4, 6, 2, 6, 3. ¿En qué día aparece por segunda vez el valor 6? Explica cómo distinguiste el día de la medición.",
                4,
            ),
        ),
        "Numera los lugares arriba de la lista. Lee posición y valor como dos datos distintos.",
    ),
    Lesson(
        "Secuencias aditivas y sustractivas",
        "Construir secuencias a partir de una suma o una resta fija.",
        "Relación y cambio",
        "Aplica la diferencia con su signo y cuenta cuántos pasos se necesitan.",
        Item(
            "Un tanque tiene 28 litros y pierde 4 litros cada minuto. ¿Cómo anotarías los valores desde el inicio hasta el tercer minuto?",
            terms=(28, 24, 20),
        ),
        "Una secuencia aditiva o sustractiva se construye con un salto fijo. Para hallar el salto, resta el valor anterior al siguiente. Un salto positivo hace crecer la lista y uno negativo la reduce.",
        (
            "Una caminata parte de la marca 17. Cada señal siguiente está 5 metros más adelante.",
            "Las primeras tres marcas son 17, 22 y 27.",
            "De la primera a la tercera he dado dos pasos de 5.",
            "A la cuarta llego con un tercer paso: 17 + 3 × 5 = 32.",
        ),
        Item("¿Cuántos saltos de 5 usas para pasar de la primera a la cuarta marca del ejemplo?", 3),
        (
            Item("Una cuenta pasa de 41 a 37 y luego a 33 restando lo mismo. ¿Cuántas unidades se quitan?", 4),
            Item("Completa el hueco: 28, __, 46, 55 con salto fijo de 9.", 37),
            Item("Empieza en 52 y quita 7 hasta escribir cinco términos. ¿Cuál es el quinto?", 24),
            Item(
                "Tania dice que desde la posición 1 hasta la posición 6 hay seis saltos. Luis dice que hay cinco. Explica quién tiene razón."
            ),
            Item(
                "Un sembrador pone una estaca en el metro 3 y luego una cada 7 metros. ¿Dónde queda la octava estaca?",
                52,
            ),
        ),
        (
            Item("Una lista se construye con saltos de −8. ¿Cuántas unidades se quitan en dos saltos?", 16),
            Item("La secuencia 62, 51, 40 desciende con un salto fijo. ¿Cuál es el siguiente término?", 29),
            Item(
                "Entre el primer término, 18, y el cuarto, 39, hay tres saltos iguales. ¿Cuál es el segundo término?",
                25,
            ),
            Item("Una secuencia tiene 31 en la posición 5 y aumenta 6 por paso. ¿Cuánto vale el segundo término?", 13),
            Item(
                "Una batería inicia con 95 unidades y gasta 8 cada tramo. Se anota el estado inicial antes de caminar. ¿Cuántas unidades quedan tras nueve tramos? Justifica el número de saltos.",
                23,
            ),
        ),
        "Dibuja un arco entre cada par de posiciones. Cuenta arcos y comprueba hacia dónde cambia la cantidad.",
    ),
    Lesson(
        "Secuencias multiplicativas sencillas",
        "Reconocer un factor constante y aplicarlo hacia adelante o hacia atrás.",
        "Generalización",
        "Distingue multiplicar por un factor de sumar una cantidad fija.",
        Item(
            "Para repartir una invitación, cada día cada persona del turno anterior invita a dos personas nuevas. Si el primer turno cuenta con 3, ¿cuántas habrá en el cuarto? Describe el cambio.",
            terms=(3, 6, 12),
        ),
        "Al multiplicar siempre por el mismo factor, el aumento en unidades puede cambiar. Para comparar dos términos consecutivos no nulos, divide el segundo entre el primero. Para retroceder un paso puedes dividir por el factor.",
        (
            "Se empaquetan volantes en 2 hojas, luego en 6 hojas, luego en 18 hojas.",
            "Al dividir 6 entre 2 y 18 entre 6, el resultado es 3 en ambos casos.",
            "Para avanzar multiplico 18 por 3. Obtengo 54.",
            "Para comprobar hacia atrás, 54 dividido por 3 recupera 18.",
        ),
        Item("En el ejemplo se pasa de 2 a 6 sumando 4. ¿Cuántas unidades se agregan de 6 a 18?", 12),
        (
            Item("Los valores 5, 20, 80 resultan de aplicar el mismo factor. ¿Cuál es?", 4),
            Item("Completa 7, 14, __, 56 si cada término duplica el anterior.", 28),
            Item("Construye cuatro términos a partir de 4, triplicando cada vez. ¿Cuál es el cuarto?", 108),
            Item(
                "Paula escribe 2, 4, 6, 8 y dice que siempre duplica. Señala el primer paso donde falla y explica la regla que sí sigue."
            ),
            Item(
                "Cada tanda nueva ocupa la mitad del espacio de la anterior. La primera ocupa 96 cm². ¿Cuánto ocupa la quinta tanda?",
                6,
            ),
        ),
        (
            Item("En «multiplica por 5 en cada paso», ¿cuál es el factor que se mantiene?", 5),
            Item("Con 9, 27, 81 se aplica el mismo factor en cada paso. ¿Qué factor es?", 3),
            Item("Se multiplica siempre por 2. El cuarto término es 88. ¿Cuánto vale el segundo?", 22),
            Item(
                "Una lista parte de 8 y multiplica por 3. Otra parte de 8 y suma 16. ¿Cuál es la diferencia entre sus terceros valores?",
                32,
            ),
            Item(
                "Una máquina añade dos copias nuevas por cada folio que se conserva. La primera tanda tiene 5 folios. Si cada nueva tanda se construye así a partir de la anterior, ¿cuántos tiene la cuarta? Explica cómo contaste las copias.",
                135,
            ),
        ),
        "Para comparar dos pasos, divide cada término por el anterior. Distingue la razón del aumento en unidades.",
    ),
    Lesson(
        "Secuencias figurativas y geométricas",
        "Relacionar la forma de la figura con la cantidad de piezas de cada etapa.",
        "Generalización",
        "Cuenta unidades mediante filas, columnas o lados compartidos.",
        Item(
            "Un mosaico cuadrado tiene 1, 4 y 9 baldosas en los tres primeros tamaños. Cada lado crece una baldosa. ¿Cómo construirías el cuarto cuadrado?",
            terms=(1, 4, 9),
        ),
        "Una figura puede construirse por etapas. Para descubrir cómo crece, observa cómo se añaden filas o columnas, qué partes se comparten y cómo contar sin contar dos veces. El modelo geométrico explica los números de la secuencia.",
        (
            "Se unen cuadrados en fila por un lado, hechos de palillos.",
            "El primer cuadrado usa cuatro palillos.",
            "Cada cuadrado nuevo aprovecha un lado existente y solo agrega otros tres.",
            "Con tres cuadrados hay 4 + 3 + 3 = 10 palillos. Los lados comunes se cuentan una sola vez.",
        ),
        Item(
            "¿Cuántos palillos son compartidos con el cuadrado anterior cada vez que se añade un cuadrado de la fila?",
            1,
        ),
        (
            Item("Un rectángulo tiene dos filas. Si cada fila se alarga tres fichas, ¿cuántas fichas se agregan?", 6),
            Item(
                "Se construye una escalera con filas de 2, 4 y 6 fichas. Agrega otra fila de 8. ¿Cuántas fichas tiene toda la escalera?",
                20,
            ),
            Item(
                "Construye una fila de cinco cuadrados de palillos unidos lado a lado. ¿Cuántos palillos requiere?", 16
            ),
            Item(
                "Camila calcula 4 × 5 para una fila de cinco cuadrados de palillos con lados compartidos. Explica qué está contando dos veces."
            ),
            Item(
                "Un mural rectangular crece por columnas de 4 baldosas. El borde incluye 2 baldosas sueltas. ¿Cuántas usa cuando se colocan 8 columnas?",
                34,
            ),
        ),
        (
            Item(
                "En una fila de 4 cuadrados hay un lado compartido entre cada par de cuadrados vecinos. ¿Cuántos lados compartidos hay?",
                3,
            ),
            Item(
                "Una figura rectangular de tres filas tiene cuadraditos en 6 columnas. ¿Cuántos cuadraditos tiene?", 18
            ),
            Item(
                "Se arma una escalera triangular con filas de 1, 2, 3 y 4 fichas. Si sigues hasta la fila 7, ¿cuántas fichas necesitas en total?",
                28,
            ),
            Item(
                "Para armar seis triángulos de palillos en fila, cada triángulo después del primero comparte exactamente un lado con el anterior. ¿Cuántos palillos se usan?",
                13,
            ),
            Item(
                "Un mosaico pasa de 4 filas con 5 fichas a 5 filas con 6 fichas. ¿Cuántas fichas se agregan? Explica cómo evitas contar dos veces la esquina.",
                10,
            ),
        ),
        "Descompón la figura en partes que puedas contar sin repetir ninguna pieza.",
    ),
    Lesson(
        "Diferencias entre términos consecutivos",
        "Calcular y comparar diferencias para describir el cambio de una secuencia.",
        "Relación y cambio",
        "Distingue una diferencia constante de una secuencia de diferencias que cambia.",
        Item(
            "Tres equipos anotan 7, 11, 16 y 22 puntos por etapa al aumentar cada salto en una unidad. ¿Qué salto vendrá después? Explica de dónde sale.",
            terms=(7, 11, 16, 22),
        ),
        "Para hallar diferencias consecutivas, resta a cada término el que está justo antes. Esas diferencias cuentan cuánto creció o disminuyó el valor en un paso. Observa si son iguales o si las diferencias siguen otra regla.",
        (
            "Una pila de filas tiene totales 10, 13, 17 y 22.",
            "Al sumar una fila, los aumentos registrados son 3, 4 y 5.",
            "Si cada fila nueva trae una ficha más que la anterior, el próximo aumento será de 6.",
            "Después de añadir la nueva fila, la pila completa tendrá 22 + 6 = 28.",
        ),
        Item("¿Qué diferencia hay entre 17 y 22 en la pila del ejemplo?", 5),
        (
            Item("Un registro muestra 12, 18 y 25. ¿Cuál es la segunda diferencia consecutiva?", 7),
            Item("Completa 40, 35, 30, __ si las diferencias consecutivas se mantienen en −5.", 25),
            Item(
                "Una secuencia comienza en 21 y sus diferencias son 3, 5 y 7 para los primeros tres cambios. ¿Cuál es el cuarto término?",
                36,
            ),
            Item(
                "Sara explica que las diferencias 1, 2 y 3 son constantes porque la lista original siempre sube. Explica qué tendría que ocurrir para que fueran constantes."
            ),
            Item(
                "Un mosaico suma cada día 2 luces más que el día anterior. Los totales de los días 1, 2 y 3 son 5, 10 y 17. ¿Cuál será el total del día 5?",
                37,
            ),
        ),
        (
            Item(
                "El término siguiente vale 23 y el anterior vale 31. ¿Cuál es su diferencia consecutiva, con signo?", -8
            ),
            Item("En una secuencia 8, 16, 26, 38, ¿cuál es la mayor de las diferencias consecutivas observadas?", 12),
            Item(
                "Del término 1 al 2 el cambio es 5, del 2 al 3 es 7 y del 3 al 4 es 9. Si el primer término es 4, ¿cuál es el cuarto?",
                25,
            ),
            Item(
                "Dos cintas inician con 14 piezas. La primera gana 2, luego 4 y luego 6. La segunda gana 4 en cada uno de los tres pasos. ¿Qué diferencia hay entre sus tamaños finales?",
                0,
            ),
            Item(
                "En el torneo se acumulan 11, 17, 25 y 35 puntos. Las ganancias consecutivas crecen de dos en dos. ¿Cuántos puntos habrá tras el próximo juego? Explica por qué el salto no es 10.",
                47,
            ),
        ),
        "Escribe el cambio debajo de cada espacio entre términos. Después compara esa nueva lista de cambios.",
    ),
)

ASSESSMENT = (
    (
        1,
        "Comprensión",
        1,
        Item("Sofía afirma que el valor del quinto término es 19. ¿Qué número se refiere a la posición?", 5),
    ),
    (2, "Comprensión", 1, Item("Una lista se forma al añadir 7 por paso. ¿Cuánto se suma en tres pasos?", 21)),
    (
        3,
        "Comprensión",
        1,
        Item(
            "Cada etapa sextuplica la anterior. ¿Por qué número multiplicas para ir a la siguiente? Escribe ese número.",
            6,
        ),
    ),
    (
        4,
        "Reconocimiento",
        1,
        Item("Una figura tiene 8 columnas de 2 botones. ¿Cuántos botones se cuentan por cada columna?", 2),
    ),
    (5, "Reconocimiento", 1, Item("Los términos comienzan con 101, 96, 91. ¿Cuál es el segundo salto, con signo?", -5)),
    (1, "Reconocimiento", 2, Item("En el recuento 6, 3, 14, 3, 0, ¿qué posición ocupa el último valor 3?", 4)),
    (2, "Aplicación", 2, Item("Se parte de 13 y se añaden 6 unidades en cada paso. ¿Cuál es el noveno término?", 61)),
    (
        3,
        "Aplicación",
        2,
        Item(
            "El primer término vale 11 y se duplica tres veces para llegar al siguiente valor pedido. ¿Cuál es ese valor?",
            88,
        ),
    ),
    (
        4,
        "Aplicación",
        2,
        Item("Se forma una escalera con filas de 3, 6, 9, 12 y 15 adoquines. ¿Cuántos adoquines hay?", 45),
    ),
    (
        5,
        "Razonamiento",
        2,
        Item(
            "En una tira los cambios son 2, 6 y 10. Su primer valor es 5. ¿Qué valor se alcanza tras esos tres cambios?",
            23,
        ),
    ),
    (
        1,
        "Razonamiento",
        3,
        Item(
            "Invierte el orden de la lista 47, 15, 33, 42, 19 y luego elimina el primer término. ¿Qué posición tiene ahora el valor 15?",
            3,
        ),
    ),
    (
        2,
        "Razonamiento",
        3,
        Item(
            "El cuarto término de una lista de saltos iguales vale 35 y el séptimo, 62. ¿Cuál es el primer término?", 8
        ),
    ),
    (
        3,
        "Transferencia",
        3,
        Item(
            "Un equipo duplica cada mañana la cantidad de folletos que imprimió la mañana anterior. El martes imprime 12. ¿Cuántos imprime el sábado?",
            192,
        ),
    ),
    (
        4,
        "Transferencia",
        3,
        Item(
            "Un marco hecho con fichas consiste en el perímetro de un cuadrado de 8 fichas por lado. Las esquinas se comparten. ¿Cuántas fichas necesita?",
            28,
        ),
    ),
    (
        5,
        "Transferencia",
        3,
        Item(
            "Una caminante registra 10, 18 y 28 minutos acumulados. Cada nuevo tramo dura 2 minutos más que el anterior. ¿Cuántos minutos habrá acumulado al terminar el quinto tramo?",
            54,
        ),
    ),
)
