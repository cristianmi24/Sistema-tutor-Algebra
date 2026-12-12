"""Módulo 8. Transferencia y resolución de problemas."""

from app.seed.curriculum import Item as Q
from app.seed.curriculum import Lesson

TITLE = "Transferencia y resolución de problemas"
GENERAL = "Generalización"
RELATION = "Relación y cambio"

LESSONS = (
    Lesson(
        "Patrones en situaciones cotidianas",
        "Elegir una regularidad para resolver una situación nueva.",
        GENERAL,
        "Identifica el mecanismo de repetición o crecimiento en un contexto distinto.",
        Q(
            "En un puesto imaginario de la Ronda del Sinú alternan dos manteles verdes y uno amarillo. ¿Cómo planearías el mantel de cada puesto sin recorrerlos todos?",
            terms=(1, 1, 2, 1, 1, 2),
        ),
        "En un contexto nuevo, primero busca qué vuelve a ocurrir. Si se repite un bloque, agrupa por tamaño del bloque. Si cambia el total, cuenta lo añadido en cada paso.",
        (
            "Una feria pone consecutivamente dos puestos de comida y uno de artesanías.",
            "Identifico un bloque de tres puestos.",
            "En 18 puestos caben seis bloques completos.",
            "Cada bloque contiene un puesto de artesanías. En 18 puestos habrá seis de artesanías.",
        ),
        Q("¿Cuántos puestos de artesanías habría en las primeras 23 ubicaciones?", 7),
        (
            Q("Se repite agua, fruta, fruta, pan para visitantes sucesivos. ¿Cuál es el tamaño del bloque?", 4),
            Q(
                "En una ruta se ponen 4 avisos la primera semana y dos más que la semana anterior cada semana siguiente. ¿Cuántos avisos se ponen en la sexta semana?",
                14,
            ),
            Q(
                "Una jornada recibe 12 voluntarios por sector y 5 en el equipo de apoyo. Escribe el total para n sectores.",
                "12*n+5",
            ),
            Q(
                "Compara un calendario de turnos que se repite semanalmente con un registro de ahorro que aumenta cada semana."
            ),
            Q(
                "Una pasarela tiene seis bancas por tramo y una de reserva. Completa los totales para n tramos.",
                "6*n+1",
                positions=(2, 5, 12),
            ),
        ),
        (
            Q("Las señales de color repiten rojo, blanco, blanco, verde. ¿Cuántos lugares ocupa un ciclo?", 4),
            Q(
                "En una exposición, cada fila nueva tiene tres carteles más que la anterior. La primera tiene 6. ¿Cuántos hay en la quinta fila?",
                18,
            ),
            Q(
                "Una ruta de práctica abre 17 cupos fijos y 8 por estación instalada. Modela los cupos para n estaciones.",
                "17+8*n",
            ),
            Q(
                "Un patio repite un bloque de cinco franjas que tiene dos azules. ¿Cuántas azules aparecen en los primeros 30 lugares?",
                12,
            ),
            Q(
                "Al inscribir equipos, se reciben 9 carnés por equipo más 3 del personal. ¿Cuántos carnés se imprimen para 17 equipos? Justifica cómo separaste los datos.",
                156,
            ),
        ),
        "Distingue si se repite el orden, si crece la cantidad o si suceden las dos cosas.",
    ),
    Lesson(
        "Problemas geométricos de crecimiento",
        "Construir una regla que respete las uniones y los bordes de una figura.",
        GENERAL,
        "Descompone el crecimiento geométrico en aportes que no se duplican.",
        Q(
            "En un vivero construyen canteros de forma rectangular compartiendo sus bordes laterales. ¿Por qué el segundo cantero podría requerir menos madera que el primero?",
            terms=(4, 7, 10),
        ),
        "Cuando una figura se une a otra, algunas piezas se comparten. Puedes contar todos los bordes y descontar las repeticiones, o contar lo que agrega cada figura más la pieza inicial.",
        (
            "Una fila de hexágonos se construye con varillas de igual longitud.",
            "El primero usa seis varillas.",
            "Cada hexágono siguiente comparte exactamente un lado y agrega cinco nuevas varillas.",
            "Para siete hexágonos se necesitan 6 + 5 × 6 = 36 varillas.",
        ),
        Q("¿Cuántas varillas usa una fila de diez hexágonos?", 51),
        (
            Q("Entre cinco canteros en fila se comparte un lado por cada par vecino. ¿Cuántos lados se comparten?", 4),
            Q("Para dos triángulos unidos por un lado, se necesitan 3 + __ palillos. Completa el número.", 2),
            Q(
                "En una fila de n pentágonos se comparte exactamente un lado por unión. Escribe cuántas varillas se usan.",
                "4*n+1",
            ),
            Q(
                "Explica cómo comprobarías el conteo de palillos si la fila se dobla pero conserva exactamente las mismas uniones."
            ),
            Q(
                "Se forma un borde cuadrado con fichas. Cada lado tiene 12, compartiendo esquinas. ¿Cuántas necesita el borde?",
                44,
            ),
        ),
        (
            Q(
                "Tres cuadrados unidos en fila comparten un lado entre cada par vecino. ¿Cuántos lados compartidos se descuentan del conteo por separado?",
                2,
            ),
            Q("Para seis pentágonos en fila que comparten un lado por unión, ¿cuántas varillas se necesitan?", 25),
            Q(
                "Si n rectángulos se unen en fila compartiendo un lado por unión, escribe el total de lados físicos.",
                "3*n+1",
            ),
            Q(
                "Un rectángulo de 8 por 5 fichas crece a 10 por 7. ¿Cuántas fichas se añadieron al rectángulo completo?",
                30,
            ),
            Q(
                "Un borde cuadrado de 11 fichas por lado se amplía a uno de 15 fichas por lado. ¿Cuántas fichas adicionales hacen falta si las esquinas se cuentan una sola vez?",
                16,
            ),
        ),
        "Haz un dibujo pequeño y marca las uniones que aparecen en dos piezas del conteo.",
    ),
    Lesson(
        "Ahorro, costos y cantidades",
        "Representar un valor inicial y un cambio repetido en un problema de costos o ahorro.",
        RELATION,
        "Modela un saldo, interpreta los parámetros y verifica unidades.",
        Q(
            "Una estudiante guarda 10 fichas iniciales y añade 4 cada semana. ¿Qué dato te permite diferenciar el ahorro acumulado del aporte semanal?",
            terms=(10, 14, 18),
        ),
        "Un saldo puede partir de una base y cambiar en cada periodo. Identifica cuándo empieza el conteo. Si n es el número de aportes ya efectuados, el ahorro total es el saldo inicial más el valor de esos aportes.",
        (
            "Un grupo empieza con seis fichas y ahorra siete cada semana.",
            "Con cero aportes el saldo es seis.",
            "Después de cuatro aportes hay 6 + 7 × 4 = 34.",
            "Para alcanzar 48, faltan 42 sobre el saldo inicial. Se necesitan seis aportes.",
        ),
        Q("¿Cuántas fichas tendría el grupo del ejemplo al cabo de nueve aportes?", 69),
        (
            Q("Un plan exige 19 fichas de registro y 5 por préstamo. ¿Cuál es el pago inicial?", 19),
            Q(
                "Empiezas con 30 y ahorras 4 por sábado. Después de tres aportes, ¿cuánto ahorraste solo en los sábados?",
                12,
            ),
            Q("Una persona compra n bolsas a 6 fichas cada una y paga 8 por entrega. Escribe el costo.", "6*n+8"),
            Q(
                "Explica la diferencia entre contar la semana inicial como semana 0 y contarla como semana 1 en un plan de ahorro."
            ),
            Q(
                "Para comprar materiales hacen falta 75 fichas. Hay 15 guardadas y se ahorran 12 cada semana. ¿Cuántas semanas hacen falta?",
                5,
            ),
        ),
        (
            Q("Antes de comprar hay 70 fichas. Se gastan 6 por paquete. ¿Cuál es el cambio con signo por paquete?", -6),
            Q("Un servicio cuesta 13 de inicio y 4 por hora. ¿Cuánto se paga por 6 horas?", 37),
            Q(
                "Hay 54 fichas y se retiran 3 cada día. Expresa el saldo para n días mientras no se vuelva negativo.",
                "54-3*n",
            ),
            Q("Un plan vale 15 + 5n y otro 8n. Halla cuántos productos hacen coincidir los planes.", 5),
            Q(
                "Hay 31 fichas. Una entrada cuesta 7. Después de pagarla se agregan 6 por semana. ¿Cuánto se tiene tras ocho aportes? Justifica el orden de las operaciones.",
                72,
            ),
        ),
        "Anota qué ocurre antes de contar el primer periodo y qué se repite en cada periodo siguiente.",
    ),
    Lesson(
        "Modelación matemática de situaciones nuevas",
        "Escoger cantidades, reglas y restricciones para construir un modelo.",
        RELATION,
        "Interpreta el resultado en el contexto y reconoce cuándo deja de aplicar el modelo.",
        Q(
            "Un depósito escolar tiene capacidad para 50 botellas. Empieza con 9 y recibe cinco por turno. ¿Qué supuesto se rompe cuando se llena?",
            terms=(9, 14, 19),
        ),
        "Un modelo representa una situación bajo condiciones. Define la entrada y la salida, escribe una regla y prueba casos. Después identifica qué entradas tienen sentido y cuándo la regla dejaría de describir la situación.",
        (
            "Un tanque de capacidad 40 empieza con 12 litros y recibe seis por minuto.",
            "Antes de llenarse, el volumen es 12 + 6n con n minutos.",
            "Después de cuatro minutos hay 36 litros. El valor 42 con n = 5 rebasa la capacidad.",
            "Después de cinco minutos, la regla simple requiere otro supuesto, por ejemplo que el sobrante se desborde.",
        ),
        Q("¿Cuántos litros marca la regla del ejemplo para tres minutos?", 30),
        (
            Q(
                "En un almacén se resta una caja por venta. Empieza con 38. ¿Cuál es la cantidad máxima de ventas sin reponer?",
                38,
            ),
            Q("Una urna solo admite 28 boletos y la regla propone que habrá 32. ¿En cuántos excede la capacidad?", 4),
            Q("Se reservan cinco sillas y se añaden 3 por equipo. Escribe la capacidad para n equipos.", "3*n+5"),
            Q(
                "Explica por qué un modelo de costos por número de viajes no suele usar n = 2,5 como cantidad de viajes completos."
            ),
            Q(
                "Una ecobolsa sostiene hasta 40 fichas. Ya tiene 7 y se agregan 4 por mano. ¿Cuántas manos completas caben antes de exceder el límite?",
                8,
            ),
        ),
        (
            Q(
                "Un reservorio inicia con 21 litros y recibe 3 por turno. ¿Cuál es el valor del modelo antes del primer turno?",
                21,
            ),
            Q(
                "Un esquema cobra 6 fichas por franja y 2 de reserva. ¿Cuánto devuelve con una entrada de 4 franjas?",
                26,
            ),
            Q(
                "En un vivero hay 18 espacios disponibles y se llenan 2 por turno. Escribe los espacios que siguen disponibles luego de n turnos.",
                "18-2*n",
            ),
            Q(
                "Un modelo da 10 + 5n pero el límite de carga es 52. ¿Cuál es el mayor n entero que funciona sin superar el límite?",
                8,
            ),
            Q(
                "Hay 7 marcadores de base y se reparten 4 por grupo, con un máximo de 59 marcadores. ¿Cuántos grupos completos permite el modelo? Explica la restricción.",
                13,
            ),
        ),
        "Define entrada, salida y dominio. Comprueba los límites antes de interpretar el cálculo.",
    ),
    Lesson(
        "Construcción autónoma de generalizaciones",
        "Proponer, comprobar y comunicar una generalización propia.",
        GENERAL,
        "Formula una regla, la pone a prueba y razona cómo se transfiere a otra situación.",
        Q(
            "Imagina una exposición con un cartel de entrada y grupos idénticos de piezas. ¿Qué regla crearías para preparar cualquier número de grupos?",
            terms=(5, 9, 13),
        ),
        "Para construir una generalización, decide cómo se forma cada caso, toma ejemplos y describe qué se conserva. Escribe una expresión, comprueba casos pequeños y explica por qué la misma relación sirve en un caso nuevo.",
        (
            "Diseño una serie de vitrinas con dos objetos por vitrina y cinco objetos en la mesa de entrada.",
            "Con una, dos y tres vitrinas obtengo 7, 9 y 11 objetos.",
            "Propongo 2n + 5, donde n es el número de vitrinas. Para doce vitrinas vale 29.",
            "El modelo también sirve para cajas de dos carteles con cinco carteles extra, porque se conserva la misma estructura.",
        ),
        Q("¿Cuánto predice la regla del ejemplo para diez vitrinas?", 25),
        (
            Q(
                "Un patrón empieza con 20, 26 y 32, y se indica que el aumento es fijo. ¿Cuántas unidades se agregan en cada posición?",
                6,
            ),
            Q(
                "Se quiere obtener 13, 19, 25, comenzando por 13 y usando un salto constante. Escribe el cuarto término.",
                31,
            ),
            Q("Diseña la expresión para una secuencia cuyo término 1 vale 17 y que crece de 4 en 4.", "4*n+13"),
            Q(
                "Inventa una situación en la que 6n + 4 represente el total. Explica qué significa cada parte y muestra dos casos."
            ),
            Q(
                "Otro estudiante usa una regla con 12 cuentas por grupo y 4 sobrantes. Trasladó la misma idea a 15 estantes. ¿Cuántas cuentas describe este nuevo caso?",
                184,
            ),
        ),
        (
            Q(
                "Un grupo propone 8n + 2 con n como número de equipos. ¿Cuánto aporta el primer equipo al valor variable?",
                8,
            ),
            Q(
                "La regla aumentará en 12 y empieza en 5. ¿Qué valor debe tener el tercer término de cualquier ejemplo compatible?",
                29,
            ),
            Q(
                "Escribe la expresión de una construcción que suma ocho por paso y cuyo término inicial vale 11.",
                "8*n+3",
            ),
            Q(
                "Una expresión 3n + 16 y otra 5n + 2 producen el mismo total para cierta posición. ¿Cuál es esa posición?",
                7,
            ),
            Q(
                "Inventa un contexto compatible con un total inicial de 9 y aumentos de 5 por etapa. Si la etapa inicial es la primera, escribe la expresión y justifica por qué conserva la relación.",
                "9+5*(n-1)",
            ),
        ),
        "Comprueba tu regla con un caso conocido y con otro inventado. Explica qué condiciones comparten.",
    ),
)

ASSESSMENT = (
    (
        1,
        "Comprensión",
        1,
        Q(
            "Para repartir material se repite una ronda con 3 cuadernos y 2 lápices. ¿Cuántos objetos tiene una ronda?",
            5,
        ),
    ),
    (
        2,
        "Comprensión",
        1,
        Q("Cada nuevo pentágono comparte un lado con el anterior. ¿Cuántas varillas nuevas agrega?", 4),
    ),
    (
        3,
        "Comprensión",
        1,
        Q("Un saldo de la forma 26 + 4n se mide desde antes del primer aporte. ¿Qué cantidad ya estaba guardada?", 26),
    ),
    (
        4,
        "Reconocimiento",
        1,
        Q("Una tina registra 10 + 3n litros con capacidad máxima 25. ¿Cuál es el límite en litros?", 25),
    ),
    (5, "Reconocimiento", 1, Q("Una propuesta usa 5n + 13. ¿Qué valor hay si no se agrega ningún grupo?", 13)),
    (
        1,
        "Reconocimiento",
        2,
        Q(
            "Un recreo repite una estación tranquila seguida de tres estaciones con juegos. ¿Cuántas estaciones tranquilas aparecen en ocho bloques completos?",
            8,
        ),
    ),
    (
        2,
        "Aplicación",
        2,
        Q(
            "Una fila de octágonos comparte un lado por unión. Escribe la regla para el total de varillas de n octágonos.",
            "7*n+1",
        ),
    ),
    (
        3,
        "Aplicación",
        2,
        Q("Una familia tiene 28 fichas y añade 11 cada semana. ¿Con cuánto cuenta después de ocho aportes?", 116),
    ),
    (
        4,
        "Aplicación",
        2,
        Q(
            "Se forma un stock inicial de 39 y se entregan cinco unidades por cuadrilla. Expresa el stock restante para n cuadrillas.",
            "39-5*n",
        ),
    ),
    (
        5,
        "Razonamiento",
        2,
        Q(
            "Dos filas tienen n piezas cada una y una tercera fila tiene tres más. Escribe una regla e interpreta el término fijo.",
            "3*n+3",
        ),
    ),
    (
        1,
        "Razonamiento",
        3,
        Q(
            "Un desfile repite un bloque de seis puestos con cuatro observadores y luego dos guías. ¿Cuántos guías aparecen en las primeras 41 posiciones?",
            13,
        ),
    ),
    (
        2,
        "Razonamiento",
        3,
        Q(
            "Un piso de 9 por 11 fichas recibe dos nuevas filas y una nueva columna, formando un rectángulo completo. ¿Cuántas piezas se añadieron?",
            33,
        ),
    ),
    (
        3,
        "Transferencia",
        3,
        Q(
            "Un taller cobra 20 de apertura y 4 por objeto. Otro cobra 7 por objeto y 2 de apertura. Encuentra la cantidad de objetos que iguala ambas tarifas.",
            6,
        ),
    ),
    (
        4,
        "Transferencia",
        3,
        Q(
            "Un bidón inicia con 41 litros. Se retiran 3 litros por viaje completo. ¿Cuántos viajes completos se pueden realizar sin agotar el agua a mitad de un viaje?",
            13,
        ),
    ),
    (
        5,
        "Transferencia",
        3,
        Q(
            "Propón un contexto que crece con la misma regla que un graderío con 5 asientos por tramo y 3 exclusivos en la entrada. Escribe la expresión para n tramos y explica por qué se conserva.",
            "5*n+3",
        ),
    ),
)
