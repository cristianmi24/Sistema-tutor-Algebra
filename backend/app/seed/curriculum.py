"""Ruta de generalización algebraica. Las claves de corrección permanecen en Task.solution."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class Item:
    text: str
    answer: int | str | None = None
    terms: tuple[int, ...] = ()
    positions: tuple[int, ...] = ()


@dataclass(frozen=True, slots=True)
class Lesson:
    title: str
    objective: str
    component: str
    evidence: str
    activation: Item
    explanation: str
    example: tuple[str, ...]
    check: Item
    practice: tuple[Item, ...]
    assessment: tuple[Item, ...]
    cue: str


LESSONS = (
    Lesson(
        "¿Qué es un patrón matemático?",
        "Reconocer una regularidad y distinguirla de una lista sin regla acordada.",
        "Generalización",
        "Describe la regla y la usa para decidir si un elemento encaja.",
        Item(
            "En el patio pusieron 1 cono, luego 2 y luego 3, agregando uno cada vez. ¿Qué pondrías después y por qué?",
            terms=(1, 2, 3),
        ),
        "Un patrón es una organización que sigue una regla. La regla permite explicar lo que ya vemos y anticipar lo que falta. Cuando solo tenemos unos pocos casos, conviene decir qué regla estamos probando.",
        (
            "Una cartelera tiene 2, 4 y 6 dibujos en los primeros tres renglones.",
            "La cartelera sigue la instrucción de añadir dos dibujos a cada nuevo renglón.",
            "Comparo 2 con 4 y 4 con 6. En ambos saltos se añaden 2 dibujos.",
            "El cuarto renglón tendrá 8 dibujos. La instrucción de añadir 2 permite comprobar la respuesta.",
        ),
        Item("¿Cuántos dibujos se agregaron entre el segundo y el tercer renglón del ejemplo?", 2, (2, 4, 6)),
        (
            Item("La lista comienza en 5 y suma lo mismo en cada paso. ¿Cuánto suma?", 3, (5, 8, 11)),
            Item("Completa el cuarto término. Se añaden 4 cada vez.", 19, (7, 11, 15)),
            Item("Empieza en 6 y suma 7 en cada paso. Escribe el tercer término.", 20),
            Item(
                "Martín usa «sumar 2» y Sara usa «duplicar». Ambos pasan de 2 a 4. Explica cuál regla lleva de 4 a 6."
            ),
            Item(
                "En un corredor se marcan 3 metros por tramo, desde la entrada. ¿A cuántos metros queda la quinta marca?",
                15,
            ),
        ),
        (
            Item(
                "La instrucción dice «cada fila tiene cinco fichas más que la anterior». ¿Cuánto cambia la cantidad en cada fila?",
                5,
            ),
            Item(
                "La diferencia entre términos debe ser constante. ¿Qué término de 9, 13, 18, 21 debe corregirse si 9, 13 y 21 son correctos?",
                18,
            ),
            Item("Empieza en 12 y quita 2 en cada paso. ¿Cuál es el cuarto término?", 6),
            Item(
                "Dos reglas coinciden al pasar de 3 a 6. Una incrementa siempre 3 y otra siempre duplica. ¿Qué valor produce la regla de duplicar en la tercera posición?",
                12,
            ),
            Item(
                "En un recorrido se señala un punto cada 6 metros, sin contar la salida. ¿Dónde pondrías la séptima marca? Explica cómo lo sabes.",
                42,
            ),
        ),
        "Compara dos pares de posiciones seguidas. ¿La misma instrucción explica cada paso?",
    ),
    Lesson(
        "Patrones de repetición",
        "Localizar el bloque más corto que se repite y anticipar posiciones.",
        "Generalización",
        "Identifica la unidad de repetición y usa ciclos para ubicar una posición.",
        Item(
            "Una pulsera alterna semilla clara, oscura y oscura. Luego vuelve a empezar. ¿Cómo anticiparías la séptima semilla?",
            terms=(1, 2, 2, 1, 2, 2),
        ),
        "El bloque de repetición contiene los elementos que vuelven en el mismo orden. Para hallar el bloque más corto, busca dónde empieza de nuevo la secuencia y comprueba que la repetición encaja más de una vez.",
        (
            "Imagina una franja con los símbolos círculo, triángulo, cuadrado, círculo, triángulo, cuadrado.",
            "El bloque empieza otra vez en la posición 4. Su largo es 3.",
            "Dos bloques llenan las primeras 6 posiciones. La posición 7 inicia otro bloque.",
            "El símbolo de la posición 7 es un círculo, igual al primero de cada bloque.",
        ),
        Item(
            "Dos vueltas llenan seis posiciones y ambas tienen el mismo bloque. ¿Cuántas posiciones tiene cada vuelta?",
            3,
        ),
        (
            Item("Se repite el bloque más corto posible. ¿Cuántas posiciones ocupa?", 4, (1, 1, 2, 3, 1, 1, 2, 3)),
            Item(
                "La clave se construye repitiendo 4, 7, 9. Ya escribiste 4, 7, 9, 4. ¿Qué número falta inmediatamente después?",
                7,
            ),
            Item("Construye tres copias de un bloque de cinco fichas. ¿Cuántas fichas necesitas?", 15),
            Item(
                "Mario propone un bloque de seis símbolos para una cinta que repite sol, luna, estrella. Explica por qué su bloque funciona y por qué otro es más corto."
            ),
            Item(
                "El adorno alterna cometas rojas y azules. Si la primera es roja, ¿cuántas azules hay en las primeras 17?",
                8,
            ),
        ),
        (
            Item(
                "La tira repite el bloque 9, 8, 7, 6, 5. ¿Cuántas posiciones recorre entre dos inicios consecutivos del bloque?",
                5,
            ),
            Item("Se repite el bloque más corto mostrado. ¿Cuántas posiciones tiene?", 3, (6, 3, 3, 6, 3, 3)),
            Item("Repite 8, 5, 0, 4. ¿Qué número queda en la posición 11?", 0),
            Item("Un mosaico repite verde, verde, amarillo. ¿Cuántas veces aparece el amarillo en 22 piezas?", 7),
            Item(
                "En una porra, después de dos palmas se da un golpe de tambor y se reinicia. ¿En qué posición suena el sexto golpe? Explica tu cuenta.",
                18,
            ),
        ),
        "Rodea mentalmente una vuelta completa. ¿Qué posiciones vuelven a comenzar esa vuelta?",
    ),
    Lesson(
        "Patrones de crecimiento",
        "Analizar cómo se forma la siguiente figura y anticipar su tamaño.",
        "Relación y cambio",
        "Distingue el tamaño de una etapa del aumento entre etapas.",
        Item(
            "En un puesto del mercado hay 2 canastas en la primera fila y se añaden 3 en cada fila siguiente. ¿Qué verías en la cuarta fila?",
            terms=(2, 5, 8),
        ),
        "En un patrón de crecimiento crece una cantidad según una regla. El tamaño cuenta todo lo que tiene la figura. El aumento cuenta solamente lo que se añade al pasar de una figura a otra. El aumento puede ser fijo o cambiar.",
        (
            "La primera figura tiene una ficha. Agrego una segunda fila de dos fichas.",
            "La segunda tiene 3 fichas en total. El aumento fue de 2.",
            "Para la tercera se añade una nueva fila de 3 fichas.",
            "La tercera tiene 6 fichas. Ahora el aumento fue de 3. Las filas hacen visible por qué cambia el aumento.",
        ),
        Item("En el ejemplo, ¿cuántas fichas se agregan al pasar de la segunda a la tercera figura?", 3, (1, 3, 6)),
        (
            Item("Una hilera crece agregando siempre el mismo número de fichas. ¿Cuál es ese aumento?", 6, (3, 9, 15)),
            Item("Las torres empiezan con 5 bloques y ganan 4 por etapa. Completa el total de la cuarta torre.", 17),
            Item(
                "Cada figura cuadrada tiene una fila y una columna más que la anterior. ¿Cuántas fichas tiene un cuadrado de lado 4?",
                16,
            ),
            Item(
                "Elena dice que 1, 4, 9 crece sumando siempre lo mismo. Si son cuadrados de lados 1, 2 y 3, explica qué se agrega al aumentar un lado."
            ),
            Item(
                "Un club recoge 7 libros la primera semana y añade 5 a la meta de cada semana siguiente. ¿Cuál es la meta de la sexta semana?",
                32,
            ),
        ),
        (
            Item("Un jardín pasó de tener 14 a tener 20 plantas. ¿Cuántas plantas representa el crecimiento?", 6),
            Item(
                "Los escalones comienzan con 4 adoquines y crecen de 5 en 5. ¿Cuántos adoquines tiene el tercer escalón?",
                14,
                (4, 9),
            ),
            Item(
                "La primera caja lleva 6 cuadernos. Cada caja nueva lleva 3 más que la anterior. ¿Cuántos lleva la octava?",
                27,
            ),
            Item(
                "Una pila tiene filas con 1, 2 y 3 piezas en la tercera etapa. En cada etapa se agrega una fila con una pieza más. ¿Cuántas piezas en total hay en la quinta etapa?",
                15,
            ),
            Item(
                "Una guirnalda cuadrada pone una luz en cada punto de una cuadrícula de 5 por 5. Se amplía a 6 por 6. ¿Cuántas luces se agregaron? Explica de dónde salen.",
                11,
            ),
        ),
        "Dibuja dos etapas juntas. Marca los elementos que solo aparecen en la nueva.",
    ),
    Lesson(
        "Elementos constantes y variables",
        "Identificar qué cantidades se mantienen y cuáles cambian.",
        "Relación y cambio",
        "Separa una parte fija de una parte que depende del número de grupos.",
        Item(
            "Cada mesa de la feria recibe tres vasos. Además hay dos vasos de reserva para toda la feria. ¿Qué cambia si llega otra mesa?",
            terms=(5, 8, 11),
        ),
        "En una situación, una cantidad constante se mantiene cuando cambia la entrada que estamos observando. Una cantidad variable puede tomar valores distintos. El total puede formarse con una parte fija y una parte que depende del número de grupos.",
        (
            "En una fila de cajas se pega una etiqueta por caja y dos etiquetas en el cartel del pasillo.",
            "Con 3 cajas se usan 3 etiquetas para las cajas y 2 para el cartel.",
            "Con 5 cajas se usan 5 etiquetas para las cajas y siguen siendo 2 para el cartel.",
            "El total pasa de 5 a 7. La parte constante tiene 2 etiquetas.",
        ),
        Item("Al retirar todas las cajas y dejar el cartel del ejemplo, ¿cuántas etiquetas quedan?", 2),
        (
            Item(
                "En cada bandeja hay cuatro botellas. Dos botellas quedan aparte para el personal. ¿Cuántas botellas hay en la parte fija?",
                2,
            ),
            Item(
                "Un préstamo tiene una cuota fija de 3 fichas y cuesta 2 fichas por día. Para 4 días, la parte variable vale 8. ¿Cuál es el total?",
                11,
            ),
            Item(
                "Cada banca tiene capacidad para 5 personas. Hay además 3 sillas individuales. ¿Cuántas personas pueden sentarse con 6 bancas?",
                33,
            ),
            Item(
                "Julia multiplica por el número de grupos el número de carteles que cada grupo recibe. Pablo además agrega un cartel para el salón. ¿Qué parte cuenta cada paso?"
            ),
            Item(
                "Dos filas de cuatro materas adornan la entrada y se agregan dos materas por corredor. ¿Cuántas hay cuando se adornan siete corredores?",
                22,
            ),
        ),
        (
            Item(
                "Un cobro dice 6 fichas de entrada y 4 por ronda. ¿Cuántas fichas se cobran aunque no juegues ninguna ronda?",
                6,
            ),
            Item(
                "En un mural hay 4 estrellas en el centro y 7 puntos por panel. Si se instalan 3 paneles, ¿cuántos puntos pertenecen únicamente a los paneles?",
                21,
            ),
            Item(
                "Un puesto imprime dos carteles para el equipo y 6 tarjetas por visitante. ¿Cuántas impresiones hace con 9 visitantes?",
                56,
            ),
            Item(
                "Con 3 estantes guardo 17 libros y con 4 estantes guardo 22. Cada estante aporta lo mismo y quedan algunos libros sobre el escritorio. ¿Cuántos libros quedan sobre el escritorio?",
                2,
            ),
            Item(
                "Una salida cuesta 9 fichas de reserva y 3 por estudiante. El grupo crece de 5 a 8 personas. ¿En cuántas fichas cambia el costo? Explica qué sucede con la reserva.",
                9,
            ),
        ),
        "Imagínate que no hay ningún grupo. ¿Qué parte permanece y cuál desaparece?",
    ),
    Lesson(
        "Descripción verbal de regularidades",
        "Describir una regla indicando el punto de partida y cómo continuar.",
        "Simbolización y lenguaje algebraico",
        "Enuncia condiciones que permiten a otra persona reconstruir el patrón.",
        Item(
            "Para marcar una pista, Ana escribe 4, 9, 14 y dice «sigue igual». Los saltos deben ser iguales. ¿Qué instrucción más clara le darías?",
            terms=(4, 9, 14),
        ),
        "Una instrucción para reconstruir un patrón debe ser lo bastante precisa para que otra persona sepa dónde comenzar y qué hacer después. «Aumenta» da una pista, mientras que «empieza en 4 y suma 5 cada vez» fija el proceso.",
        (
            "Un guardaparques registra aves en tres turnos con los valores 6, 10 y 14. Está practicando con incrementos iguales.",
            "El punto de partida es 6. Las diferencias 10 menos 6 y 14 menos 10 son 4.",
            "La instrucción es «empieza con 6 y añade 4 en cada turno».",
            "Otra persona sigue la instrucción y consigue 18 en el cuarto turno. Así puede comprobar que la descripción se entiende.",
        ),
        Item("¿Qué número se escribiría primero al seguir la instrucción del guardaparques?", 6),
        (
            Item(
                "La frase dice «empieza en 13 y quita 2 cada vez». ¿Para qué valor necesitas la parte «empieza en 13»? Escribe ese valor.",
                13,
            ),
            Item("Completa el salto de la instrucción para 21, 18, 15: «Empieza en 21 y resta ___ en cada paso».", 3),
            Item(
                "Una compañera sigue «empieza en 9 y suma 8 en cada posición». ¿Qué número obtiene en la cuarta posición?",
                33,
            ),
            Item(
                "Para 2, 6, 10, dos compañeros dicen «va aumentando» y «parte de dos y agrega cuatro». Explica cuál indicación permite reconstruir toda la secuencia."
            ),
            Item(
                "Una persona dibuja 4 puntos en la primera fila y pone el doble en cada nueva fila. ¿Cuántos puntos verá en la cuarta fila?",
                32,
            ),
        ),
        (
            Item(
                "«Comienza en 30 y quita siempre 4». ¿Cuál expresión de la instrucción determina el primer número? Escribe el número.",
                30,
            ),
            Item("Con incrementos iguales, describe el salto de 11, 18, 25. ¿Cuánto se añade?", 7),
            Item("Sigue «comienza en 3 y añade 9 cada vez». ¿Cuál es el sexto número?", 48),
            Item(
                "Ana leyó «empieza en 25 y resta 5» y escribió 25, 20, 10. Si se sigue la regla paso a paso, ¿qué número corrige el tercero?",
                15,
            ),
            Item(
                "Construye la cuarta fila de una pista con esta instrucción: «En la primera fila hay 2 marcas, luego agrega 6 en cada fila». Escribe la cantidad y explica cómo aplica la instrucción.",
                20,
            ),
        ),
        "Pon a prueba tu frase como si otra persona leyera solo la instrucción. ¿Podría producir los tres primeros casos?",
    ),
)

MODULE_TITLE = "Reconocimiento de patrones y regularidades"
MODULE_TEST = (
    (
        1,
        "Comprensión",
        1,
        Item(
            "Una regla dice «agrega 9 al término anterior». ¿Cuánto vale la diferencia entre dos términos seguidos?", 9
        ),
    ),
    (
        2,
        "Comprensión",
        1,
        Item("Cinco copias de un bloque idéntico llenan 20 puestos. ¿Cuántos puestos tiene el bloque?", 4),
    ),
    (
        3,
        "Comprensión",
        1,
        Item("La figura 2 tiene 17 puntos y la figura 3 tiene 24. ¿Cuál es el aumento entre esas etapas?", 7),
    ),
    (
        4,
        "Reconocimiento",
        1,
        Item("Se ponen 9 adornos por puerta y 5 en el aviso de entrada. ¿Cuántos adornos tiene la parte constante?", 5),
    ),
    (5, "Reconocimiento", 1, Item("Alguien dicta «comienza en 15 y suma 12». ¿Qué número se anota primero?", 15)),
    (
        1,
        "Reconocimiento",
        2,
        Item(
            "Se aplica el mismo cambio para obtener cada número. ¿Cuál es el salto que falta en «suma ___»?",
            8,
            (17, 25, 33),
        ),
    ),
    (2, "Aplicación", 2, Item("Repite 2, 8, 6, 1, 4. ¿Qué valor queda en la posición 19?", 1)),
    (
        3,
        "Aplicación",
        2,
        Item(
            "La primera estructura usa 11 piezas. Cada ampliación agrega 8. ¿Cuántas piezas tiene la estructura en la etapa 7?",
            59,
        ),
    ),
    (
        4,
        "Aplicación",
        2,
        Item("En una fila se tienen 3 lugares reservados y 7 por cada banca. ¿Cuántos lugares hay con 8 bancas?", 59),
    ),
    (
        5,
        "Razonamiento",
        2,
        Item(
            "Sigue «parte de 39 y baja 6 cada vez». Un compañero anotó 39, 33, 26. ¿Qué valor corrige la tercera posición?",
            27,
        ),
    ),
    (
        1,
        "Razonamiento",
        3,
        Item(
            "Una regla comienza en 4 y suma 4. La otra comienza en 4 y duplica. Las dos dan 8 en el segundo lugar. ¿Cuánto mayor es la tercera posición con la regla de duplicar?",
            4,
        ),
    ),
    (
        2,
        "Razonamiento",
        3,
        Item(
            "Se repite una clave de 4 letras. Las posiciones 9 y 13 corresponden al inicio del bloque. ¿Cuál es el primer inicio de bloque estrictamente después de la posición 30?",
            33,
        ),
    ),
    (
        3,
        "Transferencia",
        3,
        Item(
            "Se arma una pared de fichas con 6 filas: la primera tiene 2 fichas y cada fila siguiente tiene 2 fichas más que la anterior. ¿Cuántas fichas se necesitan para toda la pared?",
            42,
        ),
    ),
    (
        4,
        "Transferencia",
        3,
        Item(
            "Un montaje cuesta 12 fichas fijas. Hacerlo con 4 lonas cuesta 40 fichas en total. Todas las lonas cuestan lo mismo. ¿Cuánto costaría con 10 lonas?",
            82,
        ),
    ),
    (
        5,
        "Transferencia",
        3,
        Item(
            "Una alumna dicta «empieza en 6 y suma 4 hasta tener seis términos». Su compañero empieza en 4 por error y se detiene en el sexto término. ¿Cuánto le falta a su último número para alcanzar el último número correcto?",
            2,
        ),
    ),
)

REFLECTION = (
    "¿Qué aprendiste?",
    "¿Qué fue lo más difícil?",
    "¿Cómo encontraste la respuesta?",
    "¿Qué ayuda te resultó útil? Si trabajaste sin ayuda, cuéntalo.",
    "Del 1 al 5, ¿qué confianza tienes para resolver un ejercicio parecido sin ayuda? Explica tu elección.",
    "¿Qué estrategia usarías la próxima vez?",
)


def task_specs() -> list[dict[str, Any]]:
    from app.seed import (
        curriculum_arguments,
        curriculum_functions,
        curriculum_integrators,
        curriculum_language,
        curriculum_positions,
        curriculum_rules,
        curriculum_sequences,
        curriculum_transfer,
    )

    tasks = [standalone_test(0, "Diagnóstico inicial", curriculum_integrators.DIAGNOSTIC)]
    programs = (
        curriculum_sequences,
        curriculum_positions,
        curriculum_functions,
        curriculum_language,
        curriculum_rules,
        curriculum_arguments,
        curriculum_transfer,
    )
    tasks.extend(module_specs(1, MODULE_TITLE, LESSONS, MODULE_TEST))
    for number, program in enumerate(programs, 2):
        tasks.extend(module_specs(number, program.TITLE, program.LESSONS, program.ASSESSMENT))
    tasks.append(standalone_test(9, "Evaluación integradora final", curriculum_integrators.FINAL))
    return tasks


def standalone_test(number: int, title: str, items: tuple[Item, ...]) -> dict[str, Any]:
    questions: list[dict[str, Any]] = []
    answers: dict[str, int | str] = {}
    for index, item in enumerate(items, 1):
        add_item(questions, answers, item, "assessment", index)
    return task_spec(
        number,
        title,
        title,
        None,
        questions,
        answers,
        objective="Resuelve las situaciones y registra cómo llegaste a cada respuesta.",
        cue="Localiza el dato inicial y describe cómo se relacionan las cantidades.",
        standalone=True,
    )


def module_specs(
    number: int,
    title: str,
    lessons: tuple[Lesson, ...],
    assessment: tuple[tuple[int, str, int, Item], ...],
) -> list[dict[str, Any]]:
    tasks = []
    for topic, lesson in enumerate(lessons, 1):
        questions: list[dict[str, Any]] = []
        answers: dict[str, int | str] = {}
        for phase, items in (
            ("activation", (lesson.activation,)),
            ("teaching", (lesson.check,)),
            ("practice", lesson.practice),
            ("assessment", lesson.assessment),
            ("reflection", tuple(Item(text) for text in REFLECTION)),
        ):
            for index, item in enumerate(items, 1):
                add_item(questions, answers, item, phase, index)
        tasks.append(
            task_spec(
                number,
                title,
                lesson.title,
                topic,
                questions,
                answers,
                objective=lesson.objective,
                component=lesson.component,
                evidence=lesson.evidence,
                explanation=lesson.explanation,
                example=list(lesson.example),
                cue=lesson.cue,
            )
        )

    questions, answers = [], {}
    for index, (topic, competency, difficulty, item) in enumerate(assessment, 1):
        add_item(questions, answers, item, "assessment", index)
        questions[-1].update(topic=topic, competency=competency, difficulty=difficulty)
    tasks.append(
        task_spec(
            number,
            title,
            "Evaluación integradora",
            None,
            questions,
            answers,
            objective=f"Aplica lo aprendido sobre {title.lower()} en situaciones nuevas.",
            cue="Identifica el punto de partida, el lugar pedido y la instrucción que conecta ambos.",
        )
    )
    return tasks


def add_item(
    questions: list[dict[str, Any]], answers: dict[str, int | str], item: Item, phase: str, index: int
) -> None:
    code = f"{phase}-{index}"
    if item.positions:
        kind, representation = "table", "TABULAR"
    elif isinstance(item.answer, str):
        kind, representation = "generalize", "SYMBOLIC"
    elif item.answer is None:
        kind, representation = "explain", "VERBAL"
    else:
        kind, representation = "predict", "NUMERIC"
    question: dict[str, Any] = {
        "id": code,
        "kind": kind,
        "text": item.text,
        "representations": [representation],
        "phase": phase,
    }
    if item.positions:
        question["positions"] = list(item.positions)
    if item.terms:
        question["terms"] = list(item.terms)
    if item.answer is not None:
        answers[code] = item.answer
    questions.append(question)


def task_spec(
    module: int,
    module_title: str,
    title: str,
    topic: int | None,
    questions: list[dict[str, Any]],
    answers: dict[str, int | str],
    **details: Any,
) -> dict[str, Any]:
    if topic is None:
        task_type = "TRANSFER"
    elif module == 3 and topic == 2:
        task_type = "TABLE"
    elif module == 4 and topic == 4:
        task_type = "GRAPH"
    else:
        task_type = {
            1: "FIGURAL_PATTERN" if topic in {2, 3} else "NUMERIC_PATTERN",
            2: "FIGURAL_PATTERN" if topic == 4 else "NUMERIC_PATTERN",
            3: "TABLE",
            4: "TABLE",
            5: "SYMBOLIC",
            6: "FIGURAL_PATTERN" if topic == 5 else "SYMBOLIC",
            7: "JUSTIFICATION",
            8: "TRANSFER",
        }[module]
    return {
        "code": f"GA-M{module:02}-T{topic:02}" if topic is not None else f"GA-M{module:02}-EVAL",
        "task_type": task_type,
        "title": title,
        "skill": "RECURSIVE_RELATION",
        "difficulty": 2,
        "grade_min": "7",
        "grade_max": "8",
        "order_index": 1000 + 100 * module + (topic or 99),
        "statement": {
            "prompt": details["objective"],
            "pattern": {"kind": "situation"},
            "questions": questions,
            "curriculum": {"module": module, "title": module_title, "topic": topic, **details},
        },
        "solution": {"answer_by_question": answers},
    }
