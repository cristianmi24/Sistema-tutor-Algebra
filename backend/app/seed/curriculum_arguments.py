"""Módulo 7. Argumentación y justificación algebraica."""

from app.seed.curriculum import Item as Q
from app.seed.curriculum import Lesson

TITLE = "Argumentación y justificación algebraica"
GENERAL = "Generalización"

LESSONS = (
    Lesson(
        "Diferencia entre responder y justificar",
        "Sustentar una respuesta con un procedimiento que otra persona pueda verificar.",
        GENERAL,
        "Conecta datos, operaciones y conclusión en una explicación.",
        Q(
            "¿Qué información falta si alguien responde solo «19» al preguntar por los asientos de una fila de mesas?",
            terms=(4, 7, 10),
        ),
        "Responder dice qué resultado obtuviste. Justificar indica cómo y por qué se obtiene a partir de los datos. Una buena explicación aclara qué representa cada cantidad y se puede comprobar.",
        (
            "Una actividad tiene tres fichas por equipo y cuatro de reserva.",
            "Hay cinco equipos, así que la parte de equipos es 3 × 5.",
            "Agrego cuatro fichas porque la reserva se cuenta una vez.",
            "El total es 19. La cuenta 15 + 4 muestra cómo se siguieron las condiciones.",
        ),
        Q("¿Cuántas fichas del ejemplo corresponden solo a los cinco equipos?", 15),
        (
            Q("Hay dos sillas sueltas y cinco por fila. Si hay 4 filas, ¿qué cantidad representa solo las filas?", 20),
            Q("Completa la conclusión: 7 juegos de 6 y 3 fichas sueltas dan ___ fichas.", 45),
            Q(
                "Una maestra pone 8 páginas por cuaderno y una portada por cuaderno. Escribe una expresión que pueda justificar el total para n cuadernos.",
                "9*n",
            ),
            Q(
                "Explica qué aporta el cálculo 3 × 6 + 2 frente a responder únicamente «20» para una fila de seis mesas."
            ),
            Q("En un juego se agregan 4 puntos en cada una de 9 rondas y se empieza con 7. Indica el total.", 43),
        ),
        (
            Q(
                "Cuatro grupos aportan siete fichas cada uno. ¿Qué valor representa la contribución de los grupos juntos?",
                28,
            ),
            Q("En 7 × 8 + 2 se usa 2 para los elementos extra. ¿Cuánto aporta el producto por separado?", 56),
            Q("Modela el cálculo con n paquetes de nueve objetos, luego se descartan 4 del total.", "9*n-4"),
            Q(
                "Un registro parte de 12 páginas y añade 3 por carpeta. La respuesta escrita para 8 carpetas fue 27. ¿En cuántas páginas queda corta?",
                9,
            ),
            Q(
                "Un equipo prepara dos listas de 14 nombres y agrega 5 reservas. ¿Cuántos nombres hay? Explica cómo comprobar tu total.",
                33,
            ),
        ),
        "Separa en tu explicación los datos que usaste, la operación que hiciste y la conclusión.",
    ),
    Lesson(
        "Comprobación de reglas mediante casos particulares",
        "Sustituir posiciones y comparar predicciones con la construcción.",
        GENERAL,
        "Distingue comprobar posiciones de justificar una regla para todas ellas.",
        Q(
            "Una compañera propone 4n + 2 al ver 6, 10 y 14. ¿Qué harías para comprobar la regla en un caso conocido?",
            terms=(6, 10, 14),
        ),
        "Comprobar un caso significa calcular lo que predice una regla en esa posición y contrastarlo con el valor conocido. Varios aciertos apoyan la conjetura. Una comprobación finita deja abierta la pregunta por los demás casos.",
        (
            "Para una tira se propone la expresión 5n − 1.",
            "Pongo n = 1 y obtengo 4, como en el primer dibujo.",
            "Pongo n = 3 y obtengo 14. Cuento el dibujo para confirmar.",
            "Para justificarla para todas las n, habría que explicar por qué cada tramo aporta cinco y falta exactamente una pieza.",
        ),
        Q("¿Qué valor se debe contar en la figura 6 para que coincida con la regla propuesta?", 29),
        (
            Q("Si 3n + 5 es la regla, ¿qué resultado predice para la figura 7?", 26),
            Q("El dibujo de la posición 4 tiene 22 fichas. La regla 4n + 4 predice 20. ¿Cuánto le falta?", 2),
            Q(
                "Completa las predicciones de 6n + 1 para poder contrastarlas con las figuras.",
                "6*n+1",
                positions=(2, 4, 8),
            ),
            Q(
                "Explica por qué comprobar tres dibujos ayuda a detectar errores, pero aún deja trabajo para justificar la regla."
            ),
            Q(
                "Un entrepaño tiene cuatro objetos por nivel y dos en la base. Si alguien propone 6n, ¿cuánto sobreestima el total para n = 5?",
                8,
            ),
        ),
        (
            Q("¿Cuánto predice 2n + 9 en la posición 14?", 37),
            Q("El modelo predice 27 en la posición 6, pero la figura tiene 29. ¿En cuántas fichas falla?", 2),
            Q(
                "Calcula las salidas de 10n − 3 para decidir si coinciden con un registro.",
                "10*n-3",
                positions=(1, 3, 11),
            ),
            Q("La regla 2n + 7 coincide con 5n + 1 en la posición 2. ¿Cuánto difieren en la posición 6?", 12),
            Q(
                "Un tejedor agrega 9 cuentas por columna y deja 4 fijas. ¿Cuántas debes contar en un tejido con 13 columnas para confirmar la regla en ese caso?",
                121,
            ),
        ),
        "Usa el mismo número de posición en el dibujo y en la fórmula antes de comparar.",
    ),
    Lesson(
        "Identificación de errores y contraejemplos",
        "Refutar una afirmación universal mediante un caso válido que la contradiga.",
        GENERAL,
        "Elige un contraejemplo del dominio y describe la falla.",
        Q(
            "«Todos los valores de 3n + 1 son impares». Con n enteros positivos, ¿qué caso buscarías para poner esta afirmación a prueba?",
            terms=(4, 7, 10),
        ),
        "Para refutar «siempre ocurre», un solo caso que respete las condiciones y falle basta. Ese caso es un contraejemplo. Los casos deben pertenecer al dominio de la afirmación.",
        (
            "Una persona dice «2n + 3 siempre coincide con 3n + 2».",
            "En la posición 1 las dos dan 5. Ese caso es compatible.",
            "En la posición 2 dan 7 y 8.",
            "La posición 2 es un contraejemplo válido porque las dos predicciones difieren.",
        ),
        Q("¿Cuánto vale la segunda expresión en n = 4?", 14),
        (
            Q("La afirmación dice «n² siempre es par». Evalúa n² con n = 3 y escribe su valor.", 9),
            Q("Para refutar «2n + 1 es menor que 9 para todo n», prueba n = 5. ¿Qué valor obtienes?", 11),
            Q(
                "El modelo 5n + 2 debe coincidir con los tres casos conocidos. Completa las predicciones antes de compararlas.",
                "5*n+2",
                positions=(1, 3, 6),
            ),
            Q(
                "Explica por qué n = −1 no sirve para refutar una afirmación limitada a posiciones de una fila que empieza en 1."
            ),
            Q(
                "Una regla errónea para cuatro sillas por mesa y tres fijas usa 7n. ¿Cuánto se excede con cuatro mesas?",
                9,
            ),
        ),
        (
            Q("La hipótesis «5n siempre es impar» falla con n = 6. ¿Cuánto vale 5n en ese caso?", 30),
            Q("Para contrastar «3n + 5 = 6n + 2» evalúa ambas en n = 3. ¿Cuánto mayor es la segunda?", 6),
            Q(
                "La regla dice «el doble de la posición menos cinco», pero otra persona escribe 2(n − 5). Escribe la regla que coincide con la descripción.",
                "2*n-5",
            ),
            Q("¿Cuál es el primer n entero positivo para el que 2n + 4 deja de ser menor que 12?", 4),
            Q(
                "Una cerca de n cuadrículas unidas comparte un lado por cada unión. Alguien dice que 4n siempre cuenta los palillos. ¿Cuántos palillos cuenta de más con 7 cuadrículas?",
                6,
            ),
        ),
        "Busca una posición que respete las condiciones. Calcula ambas predicciones y señaliza la diferencia.",
    ),
    Lesson(
        "Comparación de estrategias equivalentes",
        "Explicar por qué dos métodos que parecen distintos producen el mismo resultado.",
        "Simbolización y lenguaje algebraico",
        "Transforma expresiones y relaciona sus términos con un conteo.",
        Q(
            "Para una escalera una persona agrupa 4(n + 2) fichas y otra cuenta 4n + 8. ¿Cómo averiguarías si ambas cuentan lo mismo?",
            terms=(12, 16, 20),
        ),
        "Puedes comparar métodos por la estructura que cuentan o por una transformación válida, como distribuir o juntar términos semejantes. Probar un par de valores ayuda a explorar, mientras la identidad explica cualquier caso permitido.",
        (
            "Para una fila, Sara dice 5n − 4 y Juan dice 1 + 5(n − 1).",
            "La primera expresión parte de 5n y retira cuatro piezas.",
            "La segunda parte de una pieza inicial y agrega cinco por cada posición posterior.",
            "Al distribuir 1 + 5n − 5 = 5n − 4. Los dos cálculos dan lo mismo.",
        ),
        Q("Escribe la forma sin paréntesis de 1 + 5(n − 1).", "5*n-4"),
        (
            Q("¿Qué valor se obtiene con 6(n + 2) en n = 3?", 30),
            Q("Completa el término fijo de 3n + 3(n + 4) cuando juntas las dos partes.", 12),
            Q("Simplifica 2(n + 3) + 4(n + 3).", "6*(n+3)"),
            Q("Explica por qué la regla n + (n − 1) es equivalente a contar el doble de n y retirar una ficha."),
            Q(
                "Un fabricante cuenta n cuadros de cuatro lados y resta n − 1 lados compartidos. Escribe el total simplificado.",
                "3*n+1",
            ),
        ),
        (
            Q("¿Cuánto vale 5(n + 4) para n = 2?", 30),
            Q("El término fijo de 7(n + 2) y el de 7n + 14 coinciden. ¿Cuánto valen ambos?", 14),
            Q("Escribe una expresión simplificada para 9 + 4(n − 1).", "4*n+5"),
            Q("Si dos totales son 3(n + 7) y 3n + 15, ¿cuál es la diferencia positiva?", 6),
            Q(
                "Un salón puede contar 4 veces un grupo de n + 6 objetos, o separar lo fijo de lo variable. Escribe la segunda expresión y justifica la igualdad.",
                "4*n+24",
            ),
        ),
        "Escribe ambos procedimientos sobre la misma figura e identifica dónde cuenta cada pieza.",
    ),
    Lesson(
        "Justificación de una regla para cualquier posición",
        "Elaborar un argumento apoyado en la construcción de la figura.",
        GENERAL,
        "Usa n como valor general y explica por qué el conteo no deja fuera ni repite piezas.",
        Q(
            "Una fila de cuadrados unidos comparte un lado en cada unión. ¿Cómo explicarías el conteo sin dibujar una fila larga?",
            terms=(4, 7, 10),
        ),
        "Justificar para cualquier posición requiere describir qué sucede en todas las figuras. Una manera es dividir la figura en partes que no se cruzan, contarlas con n y reconstruir el total.",
        (
            "Se alinean n rectángulos de palillos, compartiendo un lado vertical.",
            "Hay n bordes superiores y n inferiores.",
            "Los lados verticales son n + 1 porque contamos cada separación y los dos extremos.",
            "En total quedan 3n + 1 palillos. Las tres partes cubren toda la fila sin duplicarse.",
        ),
        Q("¿Cuántos lados verticales hay en la fila de 16 rectángulos?", 17),
        (
            Q(
                "Una escalera de n filas usa una fila más larga cada vez. ¿Cuántas filas tiene el rectángulo formado al unir dos escaleras de 13 filas?",
                13,
            ),
            Q("En n figuras hay una separación entre cada pareja adyacente. Escribe cuántas separaciones hay.", "n-1"),
            Q(
                "Una pared tiene n franjas con 4 marcas nuevas por franja y 6 marcas iniciales. Expresa el total.",
                "4*n+6",
            ),
            Q("Explica por qué la fila de n cuadrados unidos tiene n − 1 lados compartidos, incluso para n = 1."),
            Q(
                "Se construye una hilera de n triángulos. El primero usa tres palillos y cada nuevo comparte un lado. Escribe la regla para cualquier n.",
                "2*n+1",
            ),
        ),
        (
            Q(
                "Dos filas de n focos pasan por la misma esquina, que se cuenta una vez. ¿Cuántos focos se retiran del conteo duplicado?",
                1,
            ),
            Q(
                "Un jardín tiene n grupos de 8 y dos plantas en cada uno de sus dos extremos. Escribe la fórmula completa.",
                "8*n+4",
            ),
            Q(
                "Una fila de n mesas tiene 2 sillas a cada lado de cada mesa y una silla en cada extremo general. Escribe el total de sillas.",
                "4*n+2",
            ),
            Q(
                "n cuadros compartidos por un lado tendrían 4n bordes si cada uno se contara separado. Expresa los bordes físicos tras descontar las uniones.",
                "4*n-(n-1)",
            ),
            Q(
                "Una fila de cuadrados tiene 64 palillos bajo la regla de lados compartidos explicada en clase. ¿Cuántos cuadrados contiene? Justifica tu conteo.",
                21,
            ),
        ),
        "Explica la construcción con n sin elegir un caso específico como única prueba.",
    ),
)

ASSESSMENT = (
    (
        1,
        "Comprensión",
        1,
        Q("El cálculo de un equipo es 8 × 4 + 5. ¿Cuántas piezas sueltas justifica el último término?", 5),
    ),
    (2, "Comprensión", 1, Q("Comprueba la predicción de 2n + 13 en la posición 7.", 27)),
    (3, "Comprensión", 1, Q("La afirmación n² < 10 se prueba con n = 4. ¿Qué valor la contradice?", 16)),
    (4, "Reconocimiento", 1, Q("Distribuye 4(n + 7) y escribe el término constante que obtienes.", 28)),
    (5, "Reconocimiento", 1, Q("En una fila de 14 mesas hay una unión por cada par vecino. ¿Cuántas uniones hay?", 13)),
    (
        1,
        "Reconocimiento",
        2,
        Q(
            "Una respuesta cita 7 bolsas de 6 y omite 4 piezas indicadas como reserva. ¿Cuál es el total que sigue todos los datos?",
            46,
        ),
    ),
    (2, "Aplicación", 2, Q("Comprueba la predicción 4n + 15 para el punto de observación n = 12.", 63)),
    (
        3,
        "Aplicación",
        2,
        Q(
            "Una compañera dice que 5(n + 1) y 6n siempre coinciden. Evalúa con n = 2 y calcula la diferencia positiva.",
            3,
        ),
    ),
    (4, "Aplicación", 2, Q("Junta en una sola expresión 7(n − 2) + 14.", "7*n")),
    (
        5,
        "Razonamiento",
        2,
        Q(
            "Una ruta incluye n sectores con 3 marcas en cada uno y 2 marcas para todo el inicio. Escribe el total justificando cuáles no se repiten.",
            "3*n+2",
        ),
    ),
    (
        1,
        "Razonamiento",
        3,
        Q(
            "Tres personas cuentan 4n + 7, 4(n + 7) y 4n + 4 + 3. Si el modelo tiene 4 por grupo y 7 fijas, ¿cuántas expresiones describen la situación?",
            2,
        ),
    ),
    (
        2,
        "Razonamiento",
        3,
        Q(
            "Una regla candidata 7n + 3 y otra 3n + 19 coinciden para cierta posición. Encuentra esa posición para mostrar por qué comprobar solo allí no decide entre ellas.",
            4,
        ),
    ),
    (
        3,
        "Transferencia",
        3,
        Q(
            "Una regla afirma que el cuadrado de cualquier número entero positivo supera el triple de ese número. ¿Cuánto vale la diferencia n² − 3n en el caso n = 2?",
            -2,
        ),
    ),
    (
        4,
        "Transferencia",
        3,
        Q(
            "Una valla cuenta 6(n − 1) + 8 palos. Escribe una expresión equivalente que separe lo que multiplica a n de la cantidad fija.",
            "6*n+2",
        ),
    ),
    (
        5,
        "Transferencia",
        3,
        Q(
            "Se arman marcos hexagonales en fila, compartiendo exactamente un lado por unión. Escribe cuántos palillos requiere una fila de n marcos y explica el descuento.",
            "6*n-(n-1)",
        ),
    ),
)
