"""Módulo 6. Construcción de reglas generales."""

from app.seed.curriculum import Item as Q
from app.seed.curriculum import Lesson

TITLE = "Construcción de reglas generales"

LESSONS = (
    Lesson(
        "Generalización a partir de casos particulares",
        "Usar la construcción de las figuras para justificar una regla.",
        "Generalización",
        "Verifica la regla con casos y explica qué parte conserva la estructura.",
        Q(
            "En un álbum, cada página nueva tiene cuatro pegatinas y la portada tiene dos aparte. ¿Cómo pasarías de los primeros casos a una instrucción general?",
            terms=(6, 10, 14),
        ),
        "Tres ejemplos pueden sugerir una regla. Para justificar que continúa, busca una estructura compartida por todas las figuras. Los casos muestran si la regla coincide con lo que contaste. La construcción explica por qué seguirá funcionando.",
        (
            "Un pasillo tiene un poste fijo y cada tramo añade dos.",
            "Cuento 3, 5 y 7 postes en uno, dos y tres tramos.",
            "Los casos sugieren 2n + 1.",
            "La regla representa dos postes por tramo más el poste fijo. Funciona en cualquier tramo porque la construcción conserva esas partes.",
        ),
        Q("¿Cuántos postes predice la regla del ejemplo para nueve tramos?", 19),
        (
            Q("Cada posición añade un grupo de seis cuentas a un broche fijo. ¿Cuántas hay en el primer caso?", 7),
            Q(
                "Con una reserva de cuatro y siete materiales por sección, completa los totales.",
                "7*n+4",
                positions=(1, 5),
            ),
            Q("Un borde se construye con ocho fichas por bloque y once sueltas. Escribe la regla.", "8*n+11"),
            Q(
                "Explica qué evidencia adicional necesitas para pensar que una regla que coincide con los dos primeros dibujos se mantiene después."
            ),
            Q(
                "Cada estación de observación suma dos lupas y hay nueve lupas compartidas. ¿Cuántas hay cuando se instalan 17 estaciones?",
                43,
            ),
        ),
        (
            Q("Una figura tiene 3 fichas por grupo y 5 fijas. ¿Cuál es el primer total?", 8),
            Q("Para 2 y 3 parcelas hay 12 y 17 estacas. Cada parcela aporta 5. ¿Cuántas estacas son fijas?", 2),
            Q("Un kiosco arma n columnas iguales de 6 libros y deja 13 en un banco. Escribe el total.", "6*n+13"),
            Q("La regla dice 4n + 3. ¿Qué valor produciría en la posición 5 la hipótesis alternativa 3n + 4?", 19),
            Q(
                "En un sendero se añade una marca por cada tramo de 3 metros y se deja una marca en el inicio. Escribe cuántas marcas hay con n tramos y justifica.",
                "n+1",
            ),
        ),
        "Separa lo que aporta una unidad de lo que aparece en todas las figuras.",
    ),
    Lesson(
        "Generalización verbal",
        "Formular una regla con palabras que permita calcular una posición cualquiera.",
        "Generalización",
        "Compara una descripción que repite pasos con otra que usa la posición.",
        Q(
            "En el club guardan un balón de reserva y dos por equipo. ¿Qué instrucción le darías a alguien que pregunta por cualquier número de equipos?",
            terms=(3, 5, 7),
        ),
        "Una regla verbal general explica qué hacer con cualquier entrada válida. Incluye la unidad, las operaciones y el orden. Si tu regla depende de la posición, la otra persona puede usarla sin pedir el valor anterior.",
        (
            "Una fila de carpetas tiene cuatro etiquetas de color por carpeta y una blanca adicional para toda la fila.",
            "La expresión «agrega cuatro al total anterior» permite seguir paso a paso.",
            "La expresión «multiplica por cuatro el número de carpetas y luego agrega una» sirve para cualquier cantidad.",
            "Al probar la instrucción con siete carpetas obtengo 29 etiquetas.",
        ),
        Q("Siguiendo la segunda instrucción, ¿cuántas etiquetas hay con once carpetas?", 45),
        (
            Q("La instrucción dice «duplica el lugar y resta uno». ¿Cuánto vale el resultado para el lugar 8?", 15),
            Q(
                "«Multiplica la posición por 6 y agrega ___». Si en la posición 3 hay 20, ¿qué número completa la frase?",
                2,
            ),
            Q(
                "Escribe una expresión para «multiplica por nueve el número de cajas y añade tres etiquetas» usando n.",
                "9*n+3",
            ),
            Q(
                "Tienes 6, 11 y 16 en los primeros casos, agregando cinco cada vez. Explica una manera directa de calcular el valor de cualquier posición."
            ),
            Q(
                "El agua de un recipiente ocupa cinco litros de base y cuatro por botella añadida. Di cuántos litros resulta con 12 botellas.",
                53,
            ),
        ),
        (
            Q("Para «triplica la posición y después quita dos», ¿cuánto se quita después de multiplicar?", 2),
            Q(
                "«Cuenta ocho por fila y dos por cada uno de los tres bordes». ¿Cuántos elementos corresponden a los tres bordes juntos?",
                6,
            ),
            Q("Escribe «resta uno a la posición, multiplica por 7 y suma 4».", "7*(n-1)+4"),
            Q(
                "En dos instrucciones, una da 5n + 1 y la otra «multiplica la posición por 5 y suma 4». ¿Cuánto separa sus resultados?",
                3,
            ),
            Q(
                "En una mesa de juegos se parten de 10 puntos al comenzar y cada ronda añade 13. Escribe la regla para después de n rondas y explica el punto de partida.",
                "13*n+10",
            ),
        ),
        "Lee tu frase usando una posición que todavía no hayas contado.",
    ),
    Lesson(
        "Generalización simbólica",
        "Expresar y probar una regla usando n como posición.",
        "Simbolización y lenguaje algebraico",
        "Conecta cada operación con la construcción y contrasta casos que distinguen reglas.",
        Q(
            "Las primeras figuras tienen 5, 9 y 13 fichas, con cuatro fichas nuevas en cada paso. ¿Qué tendría que cumplir un cálculo con n para servir en todas las figuras?",
            terms=(5, 9, 13),
        ),
        "Una regla simbólica relaciona n con la cantidad total. Prueba valores conocidos para detectar errores. Después comprueba que sus términos corresponden a la forma de construir cualquier figura.",
        (
            "Una grilla tiene tres puntos por columna y seis en la base fija.",
            "Si n es el número de columnas, la parte variable es 3n.",
            "Agrego la base y obtengo 3n + 6.",
            "Con n = 1 obtengo 9. Para n = 10 cuento 36 sin dibujar todas las columnas.",
        ),
        Q("Escribe una expresión equivalente a 3n + 6 que agrupe todo en tres partes iguales.", "3*(n+2)"),
        (
            Q("Cada etapa agrega una fila de 6 y existen 4 fichas de base. ¿Cuánto predice 6n + 4 para n = 1?", 10),
            Q("Escribe una regla para n equipos, cada uno con dos pases, y siete pases de reserva.", "2*n+7"),
            Q(
                "Cada hilera usa cinco esquinas repetidas por posición y un punto al principio. Construye la expresión.",
                "5*n+1",
            ),
            Q(
                "Tomás afirma que 4n + 1 y n + 4 son iguales porque valen 5 con n = 1. Explica qué sucede en el segundo caso."
            ),
            Q(
                "En una fila hay un punto fijo y por cada mesa se colocan cuatro luces. Completa la tabla para comprobar tu expresión.",
                "4*n+1",
                positions=(2, 8, 15),
            ),
        ),
        (
            Q("Al reemplazar n por 4 en 6n − 1, ¿qué cantidad corresponde a la cuarta figura?", 23),
            Q(
                "Si el primer valor es 9 y cada salto añade 6, escribe una regla que se ajuste al primer término.",
                "6*n+3",
            ),
            Q("Escribe el total formado por tres filas de n cuentas con cuatro extras en cada fila.", "3*(n+4)"),
            Q("Con n = 3, ¿cuál es la diferencia entre 4n + 2 y la regla incorrecta 2n + 4?", 4),
            Q(
                "Una estantería tiene once espacios fijos y dos por piso. Modela cualquier número n de pisos y explica el papel del 11.",
                "2*n+11",
            ),
        ),
        "Comprueba el índice inicial y relaciona cada parte de tu expresión con una parte de la figura.",
    ),
    Lesson(
        "Término general de secuencias aritméticas",
        "Construir el término general a partir del término inicial y el salto.",
        "Generalización",
        "Deduce el valor inicial, la diferencia o la fórmula desde posiciones conocidas.",
        Q(
            "Una escalera cuenta 5, 11 y 17 peldaños en las primeras etapas, siempre añadiendo la misma cantidad. ¿Cómo puedes usar el primer caso para reconstruir el décimo?",
            terms=(5, 11, 17),
        ),
        "En una secuencia aritmética, la diferencia d es la misma entre términos consecutivos. Si el primero vale a, el término de posición n es a + d(n − 1). La misma relación se puede simplificar distribuyendo la multiplicación.",
        (
            "La lista empieza en 7 y luego se añaden nueve cada vez.",
            "La posición n está a n − 1 saltos del primero.",
            "Escribo 7 + 9(n − 1).",
            "Al distribuir también obtengo 9n − 2. Las expresiones son equivalentes.",
        ),
        Q("¿Qué valor tiene el término 12 de la secuencia del ejemplo?", 106),
        (
            Q("Tienes 19, 27 y 35 en tres posiciones sucesivas. ¿Qué diferencia se mantiene?", 8),
            Q("Completa el primer término si la regla es 5 + 4(n − 1).", 5),
            Q("Empieza en 14 y crece de 11 en 11. Escribe el término general.", "14+11*(n-1)"),
            Q("Explica por qué usar 7 + 9n en el ejemplo se adelanta un término."),
            Q("La quinta fila vale 36 y cada fila siguiente pierde 4. Halla el valor de la décima.", 16),
        ),
        (
            Q("Una lista empieza en 54 y disminuye 6 por lugar. ¿Cuál es su diferencia con signo?", -6),
            Q("El segundo término vale 16 y el tercero vale 24. ¿Qué valor tiene el primero?", 8),
            Q("La posición 1 vale 7 y el paso es 13. Escribe el término general.", "7+13*(n-1)"),
            Q("El término 3 vale 17 y el 8 vale 52. ¿Cuál es la diferencia fija por paso?", 7),
            Q(
                "El número de cajas en una estación vale 43 en la posición 4 y 67 en la 7. Escribe la regla general para el crecimiento aritmético y explica cómo hallaste el inicio.",
                "8*n+11",
            ),
        ),
        "Antes de escribir la regla, determina cuántos saltos separan dos casos conocidos.",
    ),
    Lesson(
        "Crecimiento figurativo y patrones no lineales",
        "Generalizar números triangulares a partir de su forma.",
        "Generalización",
        "Explica el aumento de cada fila y relaciona dos triángulos con un rectángulo.",
        Q(
            "Con filas de 1, 2, 3 y más botones se forman escaleras. Si cada figura agrega una fila, ¿cuántas piezas nuevas trae la quinta?",
            terms=(1, 3, 6, 10),
        ),
        "Al agregar una fila con una pieza más que la anterior, el salto entre figuras no es fijo. Para contar toda la escalera, puedes encajar dos copias iguales de modo que formen un rectángulo.",
        (
            "Una escalera de cuatro filas tiene 1, 2, 3 y 4 fichas.",
            "Giro otra copia para unirla con la primera.",
            "Juntas forman un rectángulo de 4 filas y 5 fichas por fila: 4 × 5.",
            "Una escalera tiene la mitad, 10 fichas. Para n filas, el mismo razonamiento da n(n + 1)/2.",
        ),
        Q("¿Cuántas fichas tiene el rectángulo formado con dos escaleras de 7 filas?", 56),
        (
            Q("La escalera tiene 5 filas. ¿Cuántas fichas añade la sexta?", 6),
            Q("Si la figura con 7 filas tiene 28 fichas, ¿cuántas tendrá al añadir la octava fila?", 36),
            Q(
                "Cada rectángulo se divide en dos escaleras iguales de n filas y n + 1 columnas. Escribe la cantidad de una escalera.",
                "n*(n+1)/2",
            ),
            Q("Explica por qué no se puede usar un mismo salto para pasar entre todos los números triangulares."),
            Q(
                "Un graderío triangular tiene una plaza en la primera fila, dos en la segunda y una más por fila. ¿Cuántas hay en 15 filas?",
                120,
            ),
        ),
        (
            Q(
                "Una figura triangular tiene 8 filas. ¿Cuántas piezas añade la fila siguiente si se mantiene la construcción?",
                9,
            ),
            Q("La figura 6 tiene 21 piezas y se agrega una fila con 7. ¿Cuál es el total siguiente?", 28),
            Q("Completa la tabla de fichas para las escaleras de n filas.", "n*(n+1)/2", positions=(4, 9, 12)),
            Q("El cuadrado de 11 por 11 tiene 121 fichas. ¿Cuántas más tiene que la escalera con 11 filas?", 55),
            Q(
                "Arma dos triángulos con 20 filas de fichas, desde 1 ficha hasta 20. ¿Cuántas fichas tienen los dos juntos? Explica cómo puedes contarlas sin sumar fila por fila.",
                420,
            ),
        ),
        "Imagina una copia girada de la escalera. Cuenta las filas y el ancho total cuando encajan.",
    ),
)

ASSESSMENT = (
    (
        1,
        "Comprensión",
        1,
        Q("Una figura tiene 8 puntos por sección y 3 puntos en un extremo. ¿Cuántos puntos se mantienen fijos?", 3),
    ),
    (2, "Comprensión", 1, Q("En «multiplica el lugar por 6 y suma 11», ¿qué número multiplicas por el lugar?", 6)),
    (
        3,
        "Comprensión",
        1,
        Q("La regla 7n + 4 describe el valor para la posición n. ¿Cuánto vale en la primera posición?", 11),
    ),
    (
        4,
        "Reconocimiento",
        1,
        Q("Los términos 23, 38 y 53 forman una secuencia aritmética. ¿Cuál es la diferencia común?", 15),
    ),
    (
        5,
        "Reconocimiento",
        1,
        Q(
            "Una escalera completa de n filas agrega n + 1 fichas en la próxima figura. ¿Cuántas agrega al pasar de la figura 12 a la 13?",
            13,
        ),
    ),
    (
        1,
        "Reconocimiento",
        2,
        Q(
            "Con 1 parqueadero hay 8 espacios, con 2 hay 13 y con 3 hay 18. Cada parqueadero aporta 5 espacios y existen espacios fijos. ¿Cuántos son fijos?",
            3,
        ),
    ),
    (
        2,
        "Aplicación",
        2,
        Q("Traduce «a cada número de equipos réstale uno, multiplica por ocho y añade quince».", "8*(n-1)+15"),
    ),
    (3, "Aplicación", 2, Q("Construye el total de tres bolsas de n fichas y tres sueltas para cada bolsa.", "3*(n+3)")),
    (
        4,
        "Aplicación",
        2,
        Q("El primer término es 12 y se suman 7 unidades en cada salto. Escribe una regla general.", "12+7*(n-1)"),
    ),
    (
        5,
        "Razonamiento",
        2,
        Q(
            "La suma de los largos de todas las filas de una escalera de 18 peldaños se obtiene con la mitad de un rectángulo de 18 por 19. ¿Cuál es la suma?",
            171,
        ),
    ),
    (
        1,
        "Razonamiento",
        3,
        Q(
            "María prueba 2n + 6 y 4n + 2 con n = 2. Ambas dan el mismo valor. ¿Cuál es la diferencia positiva entre las dos predicciones con n = 5?",
            6,
        ),
    ),
    (
        2,
        "Razonamiento",
        3,
        Q(
            "Un folleto dice «seis por puesto menos tres» y otro «seis veces la diferencia entre puestos y tres». ¿Cuánto supera la primera expresión a la segunda?",
            15,
        ),
    ),
    (
        3,
        "Transferencia",
        3,
        Q(
            "Cada día se cargan 8 cajas adicionales al depósito. En el primer día ya hay 19. Modela el número de cajas al final del día n.",
            "19+8*(n-1)",
        ),
    ),
    (
        4,
        "Transferencia",
        3,
        Q(
            "Un contador constata 31 aperturas en la etapa 5 y 66 en la 10. Cada etapa suma el mismo número. Escribe la regla para n etapas.",
            "7*n-4",
        ),
    ),
    (
        5,
        "Transferencia",
        3,
        Q(
            "Cada equipo de una liga de 15 equipos juega una sola vez con cada otro equipo. ¿Cuántos juegos se programan sin contar dos veces cada pareja? Explica la relación con una escalera de 14 filas.",
            105,
        ),
    ),
)
