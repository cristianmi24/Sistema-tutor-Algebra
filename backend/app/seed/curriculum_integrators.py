"""Bancos inéditos de diagnóstico y evaluación final."""

from app.seed.curriculum import Item as Q

DIAGNOSTIC = (
    Q("Se mantiene la misma diferencia entre números. ¿Cuánto se agrega en cada salto?", 5, (8, 13, 18)),
    Q("El bloque 1, 4, 2 se repite. ¿Qué número aparece en la octava posición?", 4),
    Q("Una columna tiene 5 fichas. Cada columna nueva añade 5. ¿Cuántas fichas hay en tres columnas?", 15),
    Q("Un bote tiene 6 piezas en el fondo y 4 por fila. ¿Cuántas son fijas?", 6),
    Q("La regla «empieza en 22 y resta 3» produce 22, 19 y 16. ¿Qué valor sigue?", 13),
    Q("En 27, 13, 32, 15, 6, ¿qué posición ocupa el 32?", 3),
    Q("Un registro empieza en 36 y pierde 4 cada paso. ¿Qué valor queda después de tres pasos?", 24),
    Q(
        "Una planta imaginaria duplica el número de hojas por día. Si hoy tiene siete, ¿cuántas tendrá pasado mañana?",
        28,
    ),
    Q(
        "Las figuras triangulares se arman con filas de 1, 2 y 3 fichas. ¿Cuántas fichas hay contando todas esas filas?",
        6,
    ),
    Q("En 11, 18, 28, ¿qué diferencia hay entre los dos últimos términos?", 10),
    Q("Cada estante tiene 12 libros. ¿Cuántos estantes contienen exactamente 60 libros?", 5),
    Q("Completa la tabla si cada caja guarda 3 latas y se cuenta una lata suelta.", "3*n+1", positions=(1, 2, 5)),
    Q("Un pase cuesta 6 de registro y 4 por visita. ¿Cuánto se paga por cinco visitas?", 26),
    Q(
        "Hay 2 fichas en la primera figura y otras 6 por cada figura posterior. ¿Cuántas fichas tendrá la figura 11?",
        62,
    ),
    Q("Entre las posiciones 2 y 18, ¿cuántos saltos hay?", 16),
    Q("Una máquina toma un número, lo triplica y suma dos. ¿Cuánto sale si entra 8?", 26),
    Q("Un punto de coordenadas (3, 21) expresa parejas entrada, salida. ¿Cuánto vale la entrada?", 3),
    Q("Escribe «cinco veces n, más una unidad».", "5*n+1"),
    Q("Encuentra n si 4n + 1 = 21.", 5),
    Q("Una fila de cubos tiene tres elementos fijos y cuatro por cubo nuevo. Escribe el total para n cubos.", "4*n+3"),
)

FINAL = (
    Q(
        "Para abrir 10 puertas se instalan tres cerrojos por puerta y un sensor general. ¿Cuántos elementos se instalan?",
        31,
    ),
    Q("Se repiten cinco colores numerados 2, 4, 9, 7, 8. ¿Qué color ocupa la posición 28?", 9),
    Q("La posición 14 vale 62 y cada salto añade 4. ¿Cuánto vale la posición 30?", 126),
    Q("Un tablero cuadrado va de 12 × 12 fichas a 13 × 13. ¿Cuántas fichas se añadieron?", 25),
    Q(
        "En un grupo de términos, el cambio entre dos consecutivos pasa de 15 a 18 y después a 21. Cada cambio crece de tres en tres. ¿Qué diferencia sigue?",
        24,
    ),
    Q(
        "Una máquina primero reduce la entrada en 8 y luego multiplica por seis. Escribe el resultado para n.",
        "6*(n-8)",
    ),
    Q(
        "Un encargo escala de 30 a 72 fichas cuando la cantidad de paquetes pasa de 3 a 9. ¿Cuántas fichas añade cada paquete si la tasa es constante?",
        7,
    ),
    Q(
        "Un jardín tiene cinco hileras. Cada hilera contiene dos grupos de n plantas y una planta extra. Escribe el total.",
        "5*(2*n+1)",
    ),
    Q("Un modelo parte de 13 y aumenta 14 por etapa. Encuentra el valor de la etapa 21 si la primera vale 13.", 293),
    Q(
        "Completa la tabla de una máquina que duplica el cuadrado de la entrada y agrega cinco.",
        "2*n^2+5",
        positions=(0, 3, 6),
    ),
    Q("Una caja contiene n fichas. Cuatro cajas y siete fichas sueltas totalizan 63 fichas. ¿Cuál es n?", 14),
    Q("Dos expresiones son 5(n + 9) y 5n + 41. ¿En cuántas unidades se separan para cualquier n?", 4),
    Q(
        "En una secuencia aritmética el término 5 vale 44 y el término 8 vale 71. Escribe una regla para la posición n.",
        "9*n-1",
    ),
    Q("Una persona generaliza que 2n + 4 siempre es más grande que n². Para n = 5, ¿cuánto supera n² a 2n + 4?", 11),
    Q(
        "El sexto término de una secuencia multiplicativa es 160, y cada término es el doble del anterior. ¿Cuál es el valor inicial?",
        5,
    ),
    Q(
        "Una fila de cuadrados de palillos comparte exactamente un lado en cada unión. Si se usaron 94 palillos, ¿cuántos cuadrados hubo?",
        31,
    ),
    Q(
        "Un tanque contiene 15 litros y recibe 6 por turno. Tiene capacidad de 100. ¿Cuántos turnos completos caben sin sobrepasar la capacidad?",
        14,
    ),
    Q(
        "Se necesitan palillos para n heptágonos consecutivos, unidos por un solo lado entre vecinos. Escribe una expresión general y justifica las uniones.",
        "6*n+1",
    ),
    Q(
        "Participan 18 personas y cada pareja entrega una tarjeta sin duplicarse. ¿Cuántas tarjetas reciben en total?",
        153,
    ),
    Q(
        "Alguna posición tiene igual total en los modelos 9n + 12 y 15n − 18. Halla la posición y explica su significado.",
        5,
    ),
)
