"""Módulo 5. Indeterminancia y lenguaje algebraico."""

from app.seed.curriculum import Item as Q
from app.seed.curriculum import Lesson

TITLE = "Indeterminancia y lenguaje algebraico"
LANGUAGE = "Simbolización y lenguaje algebraico"

LESSONS = (
    Lesson(
        "Introducción al lenguaje algebraico",
        "Leer una expresión como una instrucción de cálculo.",
        LANGUAGE,
        "Identifica términos, operaciones y agrupaciones.",
        Q(
            "Una receta usa dos cucharadas por vaso y una adicional para toda la jarra. ¿Cómo la describirías para una cantidad de vasos que aún no conoces?",
            terms=(3, 5, 7),
        ),
        "Las letras representan números. En 3n, el 3 multiplica a n aunque no esté escrito el signo. Los paréntesis muestran qué operación se hace primero.",
        (
            "Una hilera une paquetes de 2 semillas.",
            "Llamo n al número de paquetes.",
            "La expresión 2n cuenta las semillas de todos los paquetes.",
            "Si agrego 5 semillas sueltas, el total es 2n + 5.",
        ),
        Q("Si n vale 4, ¿cuánto vale 2n + 5?", 13),
        (
            Q("¿Cuál es el coeficiente de n en 7n + 4?", 7),
            Q("Completa la traducción de «n grupos de 11»: escribe la expresión.", "11*n"),
            Q("Tres bolsas contienen n fichas cada una. Hay 5 fichas fuera de las bolsas. Escribe el total.", "3*n+5"),
            Q("Para n = 4, compara 3n + 1 y 3(n + 1). Explica por qué los resultados son distintos."),
            Q("Tienes dos cajas con n lápices cada una y prestas 7 lápices. Escribe los que te quedan.", "2*n-7"),
        ),
        (
            Q("En 8n + 2, ¿qué número multiplica a n?", 8),
            Q("Escribe «dos más que el quíntuple de n».", "5*n+2"),
            Q("Evalúa 6n − 7 para n = 8.", 41),
            Q("Calcula la diferencia entre 4(9 + 3) y 4 × 9 + 3.", 9),
            Q(
                "Compras cuatro paquetes con n gomas cada uno y regalas 3. Escribe el total restante y explica qué representa n.",
                "4*n-3",
            ),
        ),
        "Lee la expresión en voz alta y comprueba qué operación queda dentro de cada grupo.",
    ),
    Lesson(
        "Cantidades desconocidas y uso de letras",
        "Representar una cantidad aún desconocida y usar una condición para hallarla.",
        "Indeterminancia",
        "Usa una letra para el valor buscado y comprueba un valor posible.",
        Q(
            "Una balanza muestra una caja cerrada y 4 fichas de un lado, y 11 fichas del otro. ¿Qué dato desconocido decide el equilibrio?",
            terms=(4, 11),
        ),
        "Una letra puede guardar el lugar de un número que aún no conocemos. Si una igualdad fija el total, puedes buscar qué número al reemplazar la letra hace verdadera la igualdad.",
        (
            "Una bolsa cerrada más 6 piedras pesan como 20 piedras iguales.",
            "Sea n el número de piedras de la bolsa.",
            "Escribo n + 6 = 20. Quito seis piedras de cada lado.",
            "Queda n = 14. Compruebo que 14 + 6 vale 20.",
        ),
        Q("Si la bolsa más 8 piedras equivale a 23, ¿cuántas hay en la bolsa?", 15),
        (
            Q("Si n + 7 = 16, ¿qué número ocupa n?", 9),
            Q("En 3n = 39, divide ambos lados por 3. ¿Cuánto queda en el lado derecho?", 13),
            Q("Un número desconocido multiplicado por 4 y aumentado en 1 da 29. ¿Cuál es?", 7),
            Q("Explica cómo compruebas una respuesta en n − 6 = 11 sin despejar otra vez."),
            Q("Una caja reparte su contenido entero en cinco grupos iguales de 7. ¿Cuántos objetos contenía?", 35),
        ),
        (
            Q("Un símbolo representa 10 − 3. ¿Cuál es su valor?", 7),
            Q("Una igualdad tiene 23 del lado derecho y n + 8 del izquierdo. Encuentra n.", 15),
            Q("Encuentra n si 6n − 4 = 32.", 6),
            Q("Las expresiones 5n + 2 y 3n + 12 tienen el mismo valor. ¿Qué n satisface la igualdad?", 5),
            Q(
                "Un grupo tiene 8 mangos sueltos y 4 bandejas iguales. En total hay 44. ¿Cuántos mangos tiene cada bandeja?",
                9,
            ),
        ),
        "Haz la misma operación a ambos lados. Sustituye tu candidato para comprobar el total.",
    ),
    Lesson(
        "Diferencias entre incógnita y variable",
        "Distinguir una letra con varios valores admisibles de otra cuyo valor se busca.",
        "Indeterminancia",
        "Explica el papel de la letra según la pregunta y las condiciones.",
        Q(
            "En «5 fichas por visita» puedes elegir cuántas visitas hacer. Ahora sabes que el total fue 35. ¿Cambió lo que significa encontrar el número de visitas?",
            terms=(5, 10, 15),
        ),
        "Una variable representa valores que pueden cambiar en una relación. Una incógnita es el valor buscado que debe cumplir una condición. La misma letra desempeña papeles distintos según la situación.",
        (
            "El costo de n recorridos es 4n y n puede valer 1, 2, 3 y más.",
            "En la regla, n representa distintos números de recorridos.",
            "Pregunto por cuántos recorridos cuestan 24 fichas. Ahora busco un valor para n.",
            "Resuelvo 4n = 24 y obtengo n = 6.",
        ),
        Q("En el ejemplo, ¿qué valor toma n cuando el costo es 40?", 10),
        (
            Q("En una tabla de 3n, prueba libremente n = 9. ¿Cuál es el valor de la salida?", 27),
            Q("Si en una relación de 7n fijas la salida en 42, ¿cuánto vale la incógnita?", 6),
            Q("Escribe el costo 6 fichas por actividad para una cantidad variable n de actividades.", "6*n"),
            Q("Compara «5n» con «5n = 35». Explica por qué solo en la segunda expresión se pide un valor específico."),
            Q(
                "Una tarifa permite escoger cualquier cantidad de viajes. Cuesta 3 por viaje y 4 de abono. Si pagaste 22, ¿cuántos viajes hiciste?",
                6,
            ),
        ),
        (
            Q("Una máquina sigue n + 14. Para probar el valor variable n = 8, ¿qué salida se obtiene?", 22),
            Q("La condición 9n = 54 fija una incógnita. Encuentra el valor.", 6),
            Q("Escribe la cantidad total de frutas de n paquetes de 13, cuando n puede variar.", "13*n"),
            Q("En una tabla de n² para n entero positivo, ¿qué n corresponde a una salida de 49?", 7),
            Q(
                "Un alquiler vale 8 + 5n, donde n cuenta horas. Si se pagaron 48 fichas, encuentra n y explica por qué ahora es una incógnita.",
                8,
            ),
        ),
        "Decide si puedes elegir varios valores para la letra o debes encontrar un valor que cumpla una condición.",
    ),
    Lesson(
        "Traducción del lenguaje natural al algebraico",
        "Traducir frases cuidando el orden y el alcance de cada operación.",
        LANGUAGE,
        "Representa con paréntesis la cantidad que una operación afecta.",
        Q(
            "Una persona promete «tres veces la cantidad más dos» y otra «tres veces la suma de la cantidad y dos». ¿En qué podrían diferir?",
            terms=(2, 5, 8),
        ),
        "Para traducir, señala la cantidad a la que se aplica cada operación. «El doble de n más 4» da 2n + 4 cuando primero duplicas n. «El doble de la suma de n y 4» da 2(n + 4).",
        (
            "La instrucción dice «multiplica por 4 la diferencia entre n y 3».",
            "La diferencia es n − 3 y se calcula primero.",
            "La multiplicación afecta ese grupo completo: 4(n − 3).",
            "Con n = 8, da 20. La expresión 4n − 3 daría 29.",
        ),
        Q("Traduce «multiplica por 5 la diferencia entre n y 2».", "5*(n-2)"),
        (
            Q("Escribe «el triple de n menos siete» entendiendo que la resta se hace al final.", "3*n-7"),
            Q("Completa «suma seis antes de duplicar n». Escribe la expresión.", "2*(n+6)"),
            Q("Expresa la mitad de la suma de n y 12.", "(n+12)/2"),
            Q(
                "Da un valor de n y explica cómo cambia el resultado entre «tres menos que el doble» y «el doble de tres menos»."
            ),
            Q(
                "Cada integrante recibe n semillas. Se juntan las de tres integrantes y se agregan 12 más. Expresa el total.",
                "3*n+12",
            ),
        ),
        (
            Q("¿Qué número se resta en «el triple de la cantidad n, disminuido en 4»?", 4),
            Q("Traduce «la suma del doble de n y 15».", "2*n+15"),
            Q(
                "Escribe «la tercera parte de n disminuido en 9», tomando primero la resta y luego dividiendo.",
                "(n-9)/3",
            ),
            Q("Una calculadora transforma n en 7(n + 4). ¿En cuántas unidades supera el resultado a 7n?", 28),
            Q(
                "Una caja contiene dos bolsas con n elementos cada una y dos sobres con 5 elementos cada uno. Expresa el total y justifica los grupos.",
                "2*(n+5)",
            ),
        ),
        "Subraya o nombra primero la cantidad completa sobre la que recae la operación.",
    ),
    Lesson(
        "Construcción e interpretación de expresiones algebraicas",
        "Construir una regla y explicar el significado de cada término.",
        LANGUAGE,
        "Evalúa, interpreta y reconoce expresiones equivalentes con apoyo de la distributiva.",
        Q(
            "Tres estantes tienen cada uno un cajón con n fichas y 2 fichas sueltas. ¿Puedes contar por estante y por tipo de ficha?",
            terms=(9, 12, 15),
        ),
        "Dos expresiones son equivalentes si producen el mismo valor para todos los valores permitidos de la variable. Con la propiedad distributiva, se puede contar por grupos o reunir por tipo sin cambiar el total.",
        (
            "Cuatro bandejas tienen cada una n vasos de agua y tres vasos de jugo.",
            "Por bandejas cuento 4(n + 3).",
            "Por tipos cuento 4n vasos de agua más 12 de jugo.",
            "Las expresiones son equivalentes porque ambas cuentan cada vaso exactamente una vez.",
        ),
        Q("Escribe sin paréntesis la expresión 4(n + 3).", "4*n+12"),
        (
            Q("¿Cuánto vale 5n + 8 cuando n vale 3?", 23),
            Q("Completa el término fijo al distribuir 7(n + 2).", 14),
            Q(
                "Tres columnas tienen n cajas cada una y en cada columna añaden 4 cajas de respaldo. Escribe el total.",
                "3*(n+4)",
            ),
            Q("El total de 2(n + 5) se puede contar como 2n + 10. Explica de dónde viene el 10."),
            Q("Para n paquetes se usan 9n etiquetas, pero se devuelven 6 sobrantes. Expresa las utilizadas.", "9*n-6"),
        ),
        (
            Q("En 3(n + 8), ¿cuánto aporta la parte fija al total?", 24),
            Q("Reescribe sin paréntesis 6(n − 2).", "6*n-12"),
            Q("Evalúa 7(n + 5) con n = 9.", 98),
            Q(
                "Las expresiones 2(n + 3) y 2n + 8 se aplican al mismo n. ¿Cuánto mayor es la segunda, cualquiera sea el n?",
                2,
            ),
            Q(
                "Un kiosco arma cinco grupos con dos tarjetas por participante n y tres extras por grupo. Escribe el total e interpreta la parte fija.",
                "5*(2*n+3)",
            ),
        ),
        "Cuenta lo que depende de n y lo que aparece aun cuando no haya ningún elemento variable.",
    ),
)

ASSESSMENT = (
    (1, "Comprensión", 1, Q("En 12n − 5, ¿cuál es el coeficiente de n?", 12)),
    (
        2,
        "Comprensión",
        1,
        Q("Si una caja y 11 fichas equivalen a 19, ¿qué número representa el contenido de la caja?", 8),
    ),
    (3, "Comprensión", 1, Q("En la regla 7n + 1, si eliges n = 4, ¿cuál es la salida?", 29)),
    (4, "Reconocimiento", 1, Q("En «seis veces la suma de n y 3», ¿qué número se agrega a n antes de multiplicar?", 3)),
    (5, "Reconocimiento", 1, Q("Al distribuir 3(n + 9), ¿cuánto aporta el término fijo?", 27)),
    (1, "Reconocimiento", 2, Q("Escribe una expresión para once grupos de n fichas y nueve fichas sueltas.", "11*n+9")),
    (2, "Aplicación", 2, Q("Resuelve 4n + 3 = 47.", 11)),
    (
        3,
        "Aplicación",
        2,
        Q("Un costo es 4 por unidad y 9 de inscripción. Si el costo total es 37, ¿cuántas unidades se adquirieron?", 7),
    ),
    (4, "Aplicación", 2, Q("Traduce «el cuádruple de la suma de n y siete, menos dos».", "4*(n+7)-2")),
    (5, "Razonamiento", 2, Q("Evalúa 8(n − 3) con n = 13 y explica qué representa la resta.", 80)),
    (1, "Razonamiento", 3, Q("Al evaluar 5(n + 2) y 5n + 2, ¿cuánto mayor es siempre la primera?", 8)),
    (
        2,
        "Razonamiento",
        3,
        Q(
            "Dos cajas iguales y 6 sueltas están en equilibrio con una caja igual y 17 sueltas. ¿Cuántas hay en cada caja?",
            11,
        ),
    ),
    (
        3,
        "Transferencia",
        3,
        Q(
            "En una feria, cada cupón vale 4 y hay una cuota fija de 5. ¿Cuántos cupones corresponden a un pago de 61? Explica el papel de la incógnita.",
            14,
        ),
    ),
    (
        4,
        "Transferencia",
        3,
        Q(
            "Después de retirar tres excedentes de n listones, se preparan seis juegos iguales con ese tamaño. Expresa el total de listones usados.",
            "6*(n-3)",
        ),
    ),
    (
        5,
        "Transferencia",
        3,
        Q(
            "Cinco filas de n asientos reciben dos adicionales cada una y hay seis adicionales al fondo. Modela el total de asientos.",
            "5*(n+2)+6",
        ),
    ),
)
