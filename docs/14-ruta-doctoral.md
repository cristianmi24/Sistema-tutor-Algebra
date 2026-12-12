# Ruta doctoral de generalización algebraica

La ruta se diseñó para séptimo y octavo. El código de la actividad conserva el módulo y el tema, por ejemplo `GA-M03-T02`. Los cuatro roles se gestionan desde la autorización existente. Las cuentas históricas de noveno conservan su historial.

## Instalación

Después de instalar las dependencias y configurar una base de datos para la aplicación, ejecuta estos comandos desde `backend` con el entorno virtual activo.

```sh
alembic upgrade head
python -m app.cli seed-base
```

La siembra es idempotente y conserva las actividades existentes. Incluye el catálogo, las reglas, las ayudas y los documentos legales. Usa el panel administrativo para las cuentas del equipo, los grupos e instituciones. En desarrollo, `python -m app.cli seed-demo` agrega cuentas de prueba.

## Recorrido y evidencias

- Ocho módulos con cinco temas cada uno. El estudiante registra una predicción, explora una explicación, recorre un ejemplo trabajado, practica, presenta la evaluación y reflexiona. Las preguntas de práctica incluyen reconocimiento, aplicación, comparación y transferencia.
- El banco contiene 200 actividades de práctica, 200 ejercicios temáticos, 120 ejercicios modulares, 20 diagnósticos y 20 integradores finales. El conteo excluye la activación, la comprobación de comprensión de cada ejemplo y las reflexiones.
- La primera entrega de cada ejercicio de evaluación incluye su procedimiento. Al completar el primer intento de toda la evaluación, se muestran resultados. La revisión permite pedir ayudas y registrar nuevas respuestas. Sus resultados se muestran por separado. En los módulos, el informe presenta resultados autónomos por tema, competencia y dificultad.
- El investigador puede cambiar los umbrales del pilotaje. El sistema conserva en cada sesión los umbrales vigentes en el momento de iniciarla. Los valores iniciales son 80 % para dominio satisfactorio y 60 % para refuerzo focalizado.
- Las respuestas numéricas y tabulares se cotejan en el servidor. Las reglas simbólicas se comparan mediante identidad de polinomios racionales sobre posiciones enteras positivas. El análisis comprueba divisiones por cero en ese dominio, incluso si al simplificar se cancelaría el factor. Las expresiones admitidas usan una sola variable y exponentes enteros no negativos acotados.
- El procedimiento y las reflexiones quedan registrados. El docente puede incluir una valoración con la rúbrica 0–3 y citar el intento que la sustenta. Las valoraciones quedan como observaciones del docente en la trayectoria. Las inferencias del tutor y las observaciones del docente tienen distintos autores en el registro.
- Los eventos curriculares guardan módulo, tema, fase, intento y versión de la actividad. Los episodios de ayuda reutilizan la línea de tiempo de investigación y los mecanismos existentes de comparación, memos, entrevistas y exportación. La búsqueda admite participante, grado, módulo, tema y tipo de actividad.

## Decisiones para el pilotaje

Los contextos de práctica son didácticos. Se requiere un pilotaje con docentes y estudiantes para calibrar el lenguaje, las ayudas, la dificultad, los descriptores y los umbrales. La revisión docente permite interpretar procedimientos válidos que producen la misma respuesta y corregir interpretaciones del tutor.

La revisión usa los ejercicios originales con retroalimentación. Quedan pendientes los bancos de reevaluación con formas paralelas, varios tipos de manipulación y construcción, la asignación de refuerzo individual desde el panel docente y un libro de códigos cualitativos con categorías relacionadas. El mapa indica finalización por módulo y conserva el orden de los temas dentro de cada módulo. La consulta de 7.º y 8.º usa el mismo banco inicial.

## Referentes consultados

- Vergel Causado, R. (2015). *Generalización de patrones y formas de pensamiento algebraico temprano*. PNA, 9(3), 193–215. Fundamenta el tránsito entre conteos, lenguaje contextual y simbolización al generalizar. [Artículo](https://doi.org/10.30827/pna.v9i3.6220)
- Rojas Garzón, P. J., y Vergel Causado, R. (2014, ficha editorial). *Procesos de generalización y pensamiento algebraico*. Revista Científica, 17(2). Orienta el papel de la indeterminancia en tareas sobre patrones. [Artículo](https://revistas.udistrital.edu.co/index.php/revcie/article/view/7753)
- Van de Pol, J., Volman, M., y Beishuizen, J. (2010). *Scaffolding in teacher–student interaction: A decade of research*. Educational Psychology Review, 22, 271–296. Fundamenta la contingencia, el desvanecimiento de ayudas y la transferencia de responsabilidad. [Artículo](https://doi.org/10.1007/s10648-010-9127-6)
- Renkl, A. (1999). *Learning mathematics from worked-out examples: Analyzing and fostering self-explanations*. European Journal of Psychology of Education. Fundamenta la combinación de ejemplos resueltos y autoexplicación. [Artículo](https://doi.org/10.1007/BF03172974)
- Durkin, K., y Rittle-Johnson, B. (2012). *The effectiveness of using incorrect examples to support learning about decimal magnitude*. Learning and Instruction. La comparación de procedimientos se usa como oportunidad para identificar y explicar diferencias. [Artículo](https://www.sciencedirect.com/science/article/pii/S0959475211000880)
- Luckin, R., y Cukurova, M. (2019). *Designing educational technologies in the age of AI: A learning sciences-driven approach*. British Journal of Educational Technology, 50, 2824–2838. Orienta la subordinación de la tecnología al diseño pedagógico. [Artículo](https://doi.org/10.1111/bjet.12861)
- Charmaz, K. (2014). *Constructing Grounded Theory* (2.ª ed.). SAGE. Fundamenta el uso de memorandos y comparación para el análisis cualitativo a cargo del equipo investigador. [Edición de la editorial](https://cmn-cdn-001.sagepub.com/books/titles/235960/att_sb1_61018.pdf)

La referencia de Pinto, Ayala y Molina (2019) queda pendiente de identificación inequívoca con el título, DOI o datos editoriales de la propuesta doctoral.
