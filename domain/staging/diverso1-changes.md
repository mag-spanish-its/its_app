# Diverso 1: from extraction to enhanced file

What changed between `diverso1.json` (the extraction, untouched) and `diverso1-enhanced.json`, and why.
Made on 18 Dec 2026. From here on, edit the enhanced file by hand and add a line here for changes that matter.

| | Extraction | Enhanced |
|---|---|---|
| Concepts | 109 | 80 (64 tracked by BKT, 16 content only) |
| Exercises | 176 | 156 |
| Items | 1,398 | 1,240 |
| Words | 584 entries | 887 different words: 642 in word groups, 245 only in concepts (section 8) |
| Languages | Spanish; English only for words | Every Spanish text has an English version next to it (section 7) |

## 1. Concepts

**Test used for every concept:** could a learner know one half and not the other? If yes, split. If the same knowledge is
behind both, merge. A rule that is only taught much later stays separate, because merging it into a concept the learner
has already mastered would hide it.

| Change | From | To | Why |
|---|---|---|---|
| Split | `presente-regulares` | `presente-ar`, `presente-er-ir` | Different endings; *-er* and *-ir* share all but two forms, so they stay together |
| Split | `irregulares-cambio-vocal` | `presente-e-ie`, `presente-o-ue`, `presente-e-i` | Three patterns that are learned and confused separately |
| Split | `preterito-perfecto` | `preterito-perfecto`, `participios-irregulares` | *he escribido* shows the tense is known and the participle is not |
| Split | `sustantivo` | gender → `articulo-determinado`; plural → `plural-sustantivos` | Choosing *el/la* is how a learner shows they know the gender |
| Regroup | `cuantificadores-muy-mucho`, `cuantificadores` | `muy-mucho`, `alguno-ninguno` | The two boxes overlapped; these are the two real choices |
| New | rules of `ser` and `estar` | `ser-estar` | Knowing the forms is not the same as choosing the verb; the book's appendix treats it as its own section |
| Merge | `gustar`, `encantar`, `verbos-valorativos`, `expresar-gustos` | `gustar` | One construction; only the verb changes |
| Merge | `frecuencia`, `marcadores-frecuencia` | `frecuencia` | Same question, *how often?* |
| Merge | `comparativos`, `mas-tarde-temprano` | `comparativos` | *más tarde que* is *más … que* with an adverb |
| Merge | `preterito-perfecto`, `preterito-perfecto-experiencias` | `preterito-perfecto` | Same form, taught in the same lesson |
| Merge | `concordancia-adjetivos`, rules of `colores` | `concordancia-adjetivos` | Colours follow the adjective rule |
| Merge | `descripcion-fisica`, `hablar-del-caracter` | `describir-personas` | Both are about choosing *ser*, *tener* or *llevar* |
| Merge | `hacer-planes`, `invitar` | `proponer-invitar` | Same phrases for suggesting, accepting and refusing |
| Merge | `expresar-opinion`, `acuerdo-desacuerdo` | `opinion-acuerdo` | Taught and practised together |
| Merge | `pedir-informacion-restaurante`, `pedir-restaurante` | `en-el-restaurante` | One situation |
| Merge | `dar-pedir-informacion-personal`, `preguntar-nacionalidad` | `informacion-personal` | One situation |
| Dissolve | `querer`, `almorzar-merendar`, `presente-ir-hacer-jugar` | stem changes, `presente-yo-irregular`, `presente-ir` | Single verbs are examples of a pattern, not concepts |
| Reshape | `por-porque-para` | `por-para` | *porque/para* is already taught in unit 3; *por* is what is new in unit 9 |
| Reshape | rules of `dias-semana` | `situar-en-el-tiempo` | *el martes / los lunes* says when something happens |
| Reshape | rules of `deportes` | `jugar-practicar` | The rule is which verb to use; the sports are vocabulary |
| Rename | `numeros-20-100` | `numeros-0-100` | Dates and other exercises need the numbers below 20 |

**Word lists are no longer concepts (19):** `relaciones-familiares`, `relaciones-sociales`, `estado-civil`, `adjetivos-caracter`,
`describir-ciudad`, `verbos-movimiento-tiempo`, `deportistas`, `acontecimientos-deportivos`, `la-competicion`,
`comidas-del-dia`, `medidas-cantidades`, `cocinar`, `formas-cocinar-comer`, `el-cine`, `estaciones`, `estados-de-animo`,
`tipos-de-clima`, `medios-transporte`, `alojamientos`. Their rules and examples moved to the matching word group (`rules`).

**Content only, not tracked (16):** `informacion-personal`, `direcciones-electronicas`, `entonacion-interrogativa`, `sonidos-juntos`, `conectores-temporales`, `correo-informal`, `letras-no-pronuncian`, `en-el-restaurante`, `pronombres-oi`, `digrafos-ch-ll`, `proponer-invitar`, `opinion-acuerdo`, `ll-y`, `voseo`, `dar-direcciones`, `abreviaturas`.
These are set phrases or pronunciation, where right and wrong answers do not measure one skill. `voseo` is here because the
target variety is Spain, and `pronombres-oi` because the book only lists it in the appendix.

**The book's Spanish is kept.** Every rule and example of the extraction is in the enhanced file, in the `rules` of a concept or
word group, word for word. Two exceptions: the mistake on p. 30 (section 5) and the footnote on *todo recto* in
`dar-direcciones`, which is folded into the rule it belongs to. Rules that were regrouped or corrected carry `"edited": true`.

**Added to every concept:** `id_en`, `title_en`, `tracked`, and a short `explanation` / `explanation_en` for the learner. Both
explanations are written by Claude; the book's own explanation is in `rules`.

## 2. Added content

- **Two exercises missed in the extraction**: p. 169 (Destrezas 1, question 3) and p. 185 (Destrezas 1, question 3).
- **Word groups** *Saludos*, *Despedidas* (p. 117), *Idiomas* (from p. 127) and the numbers 0–19 (p. 110), because exercises in units 1–9 use them.
- **`revisits`** on lessons: older concepts that come back, from the book's *Repasa* notes and from the merges above.
- **IDs** on exercises, items and word groups, and **`targets`** on every gap.

## 3. Removed exercises (24)

Every exercise must be solvable from its own text.

| Unit | Page | Exercise | Items | Reason |
|---|---|---|---|---|
| 2 | 133 | 11 | 6 | cannot be graded fairly |
| 4 | 149 | 12 | 8 | cannot be graded fairly |
| 6 | 75 | 2A | 8 | cannot be graded fairly |
| 2 | 30 | 1A | 6 | needs a picture |
| 2 | 131 | 1 | 9 | needs a picture |
| 3 | 143 | 21 | 8 | needs a picture |
| 8 | 179 | 1 | 8 | needs a picture |
| 5 | 66 | 3 | 8 | needs a text or recording that is not in this file |
| 5 | 159 | 25 | 7 | needs a text or recording that is not in this file |
| 8 | 94 | 1C | 6 | needs a text or recording that is not in this file |
| 9 | 103 | 4B | 7 | needs a text or recording that is not in this file |
| 9 | 104 | 1B | 11 | needs a text or recording that is not in this file |
| 9 | 190 | 18 | 8 | needs a text or recording that is not in this file |
| 1 | 22 | 1A | 5 | tests reading or general knowledge, not a taught concept or word |
| 1 | 23 | 3A | 8 | tests reading or general knowledge, not a taught concept or word |
| 1 | 129 | Destrezas 1 | 4 | tests reading or general knowledge, not a taught concept or word |
| 2 | 134 | 14 | 4 | tests reading or general knowledge, not a taught concept or word |
| 5 | 62 | 1A | 6 | tests reading or general knowledge, not a taught concept or word |
| 5 | 161 | Destrezas 1.2 | 3 | tests reading or general knowledge, not a taught concept or word |
| 6 | 71 | 3A | 6 | tests reading or general knowledge, not a taught concept or word |
| 6 | 163 | 3 | 11 | tests reading or general knowledge, not a taught concept or word |
| 8 | 92 | 2A | 3 | tests reading or general knowledge, not a taught concept or word |
| 9 | 104 | 1A | 8 | tests reading or general knowledge, not a taught concept or word |
| 9 | 187 | 3 | 9 | tests reading or general knowledge, not a taught concept or word |

Single items removed:

- u2 p.132 6, item 7: any nationality would be right
- u3 p.45 3D, item 3: needs the drawing
- u8 p.183 17, item 1: general knowledge about Argentina (the grid fits «diverso»)

## 4. Moved exercises

Moved to the lesson where everything they need has been taught. Page and number still say where they are printed.

| Exercise | Now in |
|---|---|
| u1 p.125 18 | unit 1, Presentaciones |
| u1 p.128 self-test question 6 | unit 3, Un barrio |
| u2 p.136 self-test question 19 | unit 3, Un barrio |
| u4 p.51 4A | unit 4, Rutina diaria |
| u4 p.51 4B | unit 4, Rutina diaria |
| u4 p.147 3 | unit 4, Rutina diaria |
| u4 p.148 6 | unit 8, El clima perfecto |

## 5. Corrected answers and texts

**Wrong in the extraction:** the unit 8 crossword (p. 183, ex. 17). The grid fits *diverso* for clue 1 and *estación* for clue 3; the
extraction had *templado / húmedo / árido* and *estaciones*. Clue 1 is removed (general knowledge); clue 3 accepts both forms.

**Too narrow in the extraction** (more answers are right):

| Exercise | Item | Added |
|---|---|---|
| u1 p.21 3A | Son ___. (Italia) | italianas |
| u1 p.21 3A | Son ___. (Francia) | francesas |
| u1 p.123 6 | ¿___ francés? – ¿Yo? Sí, de París. | Es |
| u1 p.125 12 | ___ se llama Laura. | Usted |
| u1 p.125 12 | ___ tiene 80 años. | Ella |
| u1 p.25 2A | ___ – Me llamo Fabián. | ¿Cómo se llama?, ¿Cómo se llama usted? |
| u1 p.25 2A | ___ – Tengo 18 años. | ¿Cuántos años tiene?, ¿Cuántos años tiene usted? |
| u1 p.25 2A | ___ – Vivo en Valparaíso. | ¿Dónde vive?, ¿Dónde vive usted? |
| u1 p.25 2A | ___ – Soy chileno. | ¿De dónde es?, ¿De dónde es usted? |
| u1 p.25 2A | ___ – Hablo inglés y alemán. | ¿Qué idiomas habla?, ¿Qué idiomas habla usted? |
| u1 p.25 2A | ___ – Mi cumpleaños es el 1 de septiembre. | ¿Cuándo es su cumpleaños? |
| u3 p.143 20 | armario | Cuarto de baño, Cocina |
| u3 p.143 20 | televisor | Dormitorio, Cocina |
| u3 p.143 20 | escritorio | Salón |
| u3 p.143 20 | lámpara | Terraza |
| u5 p.157 15 | Si quieres ___ en el concurso, es necesario… | competir |
| u5 p.157 15 | Si queréis ___, tenéis que seguir todas las… | ganar |
| u6 p.165 12 | Después, ___ en una sartén con aceite de oli… | se echan |
| u7 p.173 12 | ¿Te apetece ir conmigo y con Sofía de compra… | Hacer propuestas |
| u7 p.175 21 | divertirse · ___ · ___ | diversión, divertido/-a |
| u7 p.175 21 | ___ · el aburrimiento · ___ | aburrido/-a |
| u7 p.175 21 | ___ · ___ · descansado | descanso |
| u8 p.91 2A | En Santa Cruz está nublado ___ hace sol en T… | pero |
| u9 p.188 5 | un taxista | sabe conducir un coche, sabe manejar |
| u9 p.188 5 | un músico | sabe tocar |
| u3 p.139 2 | all 10 items | *unos/unas*, *ningún/ninguna* and *pueblo* variants |

**Mistakes printed in the book:**

- p. 30: *Elena es la hija de Alberto* → *de Juan* (Alberto is her grandfather).
- p. 113: *dice* for the *ellos* form of *decir* → *dicen*. Already corrected, without a note, in the extraction.
- p. 168: *restautrante* → *restaurante*. Already corrected, without a note, in the extraction.

**Texts fixed:**

- u1 p.126 19, item 1: Te llamas Antonio? – Sí. – ¿Antonio Castro? – Sí, Castro es ___ prime… → ¿Te llamas Antonio? – Sí. – ¿Antonio Castro? – Sí, Castro es ___ primer apellido.
- u1 p.126 20, item 3: Athetic (70): ___ puntos. → Athletic (70): ___ puntos.
- u3 p.45 3D, item 1: El sofá está ___ de la estantería. → La estantería está detrás del sofá. → El sofá está ___ de la estantería.
- u3 p.45 3D, item 2: El espejo está ___ de la chimenea. → La chimenea está debajo del espejo. → El espejo está ___ de la chimenea.
- u9 p.191 23, item 3: ¡Qué suerte! ¿Estudia? ¿Trabaja? – ___ (tener) muchos trabajos, ___ (… → ¡Qué suerte! ¿Y estudia? ¿Trabaja? – ___ (tener) muchos trabajos, ___ (hacer) varias películas…

## 6. Reworded instructions (69)

Instructions that mention a picture, a recording, a classmate or another page. `[…]` stands for a text included in the instruction.

| Exercise | Printed | Now |
|---|---|---|
| u1 p.20 1A | Mira los objetos. Escucha y escribe los artículos (el, la, los, las). | Escribe los artículos (el, la, los, las). |
| u1 p.20 2A | Escucha a Erika (E) y a Alejandro (A) en su primer día de clase. Completa la conversación con las siguientes… | Erika y Alejandro están en su primer día de clase. Completa la conversación con las siguientes palabras. |
| u1 p.21 2C | Escucha a la señora Martínez y al señor López en su primer día de trabajo. Lee la conversación y señala lo qu… | La señora Martínez y el señor López están en su primer día de trabajo. Elige la opción correcta. |
| u1 p.21 3A | Mira las fotografías. Todos son alumnos de una clase de español. Escribe la información que falta debajo de c… | Todos son alumnos de una clase de español. Escribe la nacionalidad que falta. |
| u1 p.21 3B | Completa. | Completa con el país o con la nacionalidad. |
| u1 p.124 9 | ¿Tú o usted? Mira las fotos. Escucha el programa de radio y completa los diálogos. | ¿Tú o usted? Completa los diálogos. |
| u1 p.124 11 | Lee los datos de cada foto y escribe la nacionalidad. | Escribe la nacionalidad. |
| u1 p.23 2B | Escucha otra vez y completa. | Escribe los números con letras. |
| u1 p.125 18 | Completa y contesta a las preguntas. | Completa las preguntas. |
| u1 p.126 20 | Mira la clasificación de la liga de fútbol española. Escribe los números con letras. | Escribe los números con letras. |
| u1 p.25 2A | Escribe las preguntas adecuadas para obtener la siguiente información. | Escribe las preguntas. |
| u1 p.127 28 | Revisa el vocabulario de la unidad. Escribe cuatro palabras en cada grupo. Tienes la primera letra. | Escribe una palabra del vocabulario de la unidad que empiece por la letra indicada. |
| u2 p.31 3 | Escucha a Lara y a Daniela y completa los diálogos con los siguientes pronombres. | Completa los diálogos con los siguientes pronombres. |
| u2 p.132 8 | Mira los dibujos y escribe el pronombre demostrativo correspondiente. | Escribe el demostrativo correspondiente. |
| u2 p.133 12 | Arturo Villavicencio es un investigador medioambiental, premio Nobel de la Paz 2007. Completa la descripción… | Arturo Villavicencio es un investigador medioambiental, premio Nobel de la Paz 2007. Completa la descripción… |
| u2 p.34 1B | ¿Cómo son estos adjetivos? Completa la siguiente tabla utilizando el cuadro de léxico. | ¿Cómo son estos adjetivos: positivos o negativos? |
| u2 p.36 2 | Lee este breve artículo sobre la gente de Ecuador y complétalo con las siguientes palabras. Después, escucha… | Lee este breve artículo sobre la gente de Ecuador y complétalo con las siguientes palabras. |
| u2 p.137 Destrezas 1.5 | Lee el apartado TELEVISIÓN / RADIO. Busca el contrario. […] | Escribe el contrario. |
| u3 p.40 2 | Escribe en tu cuaderno una lista de palabras que sabes en español con el artículo determinado. Después, lee l… | Cambia el artículo determinado por el artículo indeterminado. |
| u3 p.140 6 | Escribe frases con muy, mucho, mucha, muchos y muchas. Hay más de una opción. | Completa las frases con muy, mucho, mucha, muchos o muchas. |
| u3 p.45 3D | Ahora, completa las frases con las palabras que faltan. […] | Di lo contrario: completa la segunda frase. |
| u3 p.145 Destrezas 1.4 | Lee la respuesta en el foro: ¿cuál es la palabra que falta en a, b y c? | Completa con hay, está o están. |
| u4 p.51 4A | Busca en las actividades de David los verbos conjugados en tercera persona y escríbelos. Aquí tienes los infi… | Escribe los verbos en tercera persona del singular (él, ella). |
| u4 p.51 4B | Ahora, clasifica todos los verbos en esta tabla. Después, señala los verbos reflexivos con ✔. | Clasifica los verbos en regulares o irregulares. |
| u4 p.148 6 | ¿Cuándo hace las siguientes actividades Edurne, más tarde o más temprano que Mariam? | ¿Edurne hace estas cosas más tarde o más temprano que Mariam? |
| u4 p.148 10 | Vuelve a leer el texto y clasifica los verbos en regulares e irregulares. | Clasifica los verbos en regulares o irregulares. |
| u4 p.55 3B | Vuelve a leer el folleto sobre Machu Picchu y completa este texto con la información que falta. Escribe los n… | Lee los horarios de Machu Picchu y completa el texto. Escribe los números con letras. […] |
| u5 p.60 1B | ¿Cuáles son deportes de equipo y cuáles son deportes individuales? | ¿Son deportes de equipo o deportes individuales? |
| u5 p.61 3A | Observa el cuadro y completa los números que faltan. | Completa los números que faltan. |
| u5 p.61 3B | Lee esta información sobre los Juegos Olímpicos de Londres y escribe los números con letras. | Escribe con letras estos números de los Juegos Olímpicos de Londres. |
| u5 p.155 1 | ¿Cuáles de estos deportes no se juegan con un balón o pelota? | ¿Se juega con balón o pelota? |
| u5 p.155 2 | Escribe deportes que van con el verbo jugar y deportes que van con el verbo practicar. Algunos pueden ir con… | ¿Qué verbo va con cada deporte: jugar o practicar? Algunos pueden ir con los dos verbos. |
| u5 p.155 4 | Escribe los deportes del ejercicio 1 que se juegan en los siguientes lugares. | ¿Dónde se practican estos deportes? |
| u5 p.156 11 | El verbo encantar funciona como gustar. Primero, completa el cuadro. Después, escribe tres cosas que te encan… | El verbo encantar funciona como gustar. Completa el cuadro. |
| u5 p.65 4A | Lee estas frases sobre otro concurso que se llama Palabras. Clasifícalas en la siguiente tabla en obligatoria… | Lee estas frases sobre el concurso Palabras. ¿Es obligatorio u opcional? |
| u5 p.65 5 | Mira y escucha estas palabras. Marca si oyes un sonido fuerte (F) o suave (S). | ¿La g o la j de estas palabras es un sonido fuerte (F) o suave (S)? |
| u5 p.158 22 | Lee y escucha estas frases. Subraya los sonidos fuertes de la g / j. | ¿La g o la j de la palabra indicada es un sonido fuerte o suave? |
| u5 p.159 26 | Completa este podcast sobre el fútbol con las siguientes palabras. Después, escucha y comprueba. | Completa este texto sobre el fútbol con las siguientes palabras. |
| u6 p.70 1A | Escribe al lado de cada alimento los artículos el, la, los o las. | Escribe los artículos el, la, los o las. |
| u6 p.165 10 | ¿Recuerdas qué ingredientes se necesitan para hacer un gazpacho? Completa el texto con las siguientes palabra… | Completa los ingredientes del gazpacho con las siguientes palabras. |
| u6 p.165 11 | Combina las siguientes palabras con los verbos. Hay muchas posibilidades. | ¿Qué puedes hacer con estos alimentos? Hay muchas posibilidades. |
| u6 p.74 1C | Escucha otra vez y completa las frases con las palabras que faltan. ¿Sabes qué son esas palabras y para qué s… | Completa las frases con los pronombres que faltan. |
| u6 p.166 14 | Clasifica los siguientes alimentos en la tabla. | Clasifica los siguientes alimentos. |
| u6 p.166 15 | ¿Qué es? Lee las descripciones y escribe al lado a qué comida o bebida se refieren. | ¿Qué es? Lee las descripciones y escribe a qué comida o bebida se refieren. |
| u6 p.167 19 | Completa las frases con los verbos que faltan. Después, escucha y comprueba. | Completa las frases con los verbos que faltan. |
| u6 p.167 21 | Responde a las preguntas como en el ejemplo. | Completa las respuestas con lo, la, los o las. |
| u6 p.77 2 | Las siguientes expresiones se dicen cuando alguien come (en catalán, en gallego y en euskera), ¿cómo se dice… | ¿Qué se dice en español cuando alguien come? |
| u7 p.171 1 | Relaciona un elemento de cada columna para hablar de planes para el fin de semana. | Relaciona cada verbo con su complemento para hablar de planes. |
| u7 p.171 2 | Completa la siguiente conversación con estos verbos. Después, escucha y comprueba. | Completa la siguiente conversación con estos verbos. |
| u7 p.172 6 | Mira la agenda de Jordi. Escribe sus planes para el fin de semana. […] | Lee la agenda de Jordi y escribe sus planes para el fin de semana. […] |
| u7 p.82 2B | Lee este mensaje del grupo de amigos de Facebook de Ana. ¿Quién acepta y quién rechaza su invitación? […] | Lee los mensajes. ¿Quién acepta y quién rechaza la invitación de Ana? […] |
| u7 p.172 11 | Ahora señala cuáles de estos verbos que aparecen en el texto anterior funcionan como gustar. | ¿Qué verbos funcionan como gustar? |
| u7 p.173 12 | Clasifica las frases en la tabla: escribe el número de frase donde corresponda y después añade una frase nuev… | ¿Para qué sirve cada frase? Clasifícalas. |
| u7 p.84 1B | Ahora, vuelve a escuchar. Dos de estas frases no aparecen en el diálogo, ¿cuáles son? | ¿Para qué sirve cada frase? Clasifícalas. |
| u7 p.175 21 | Completa esta tabla. | Completa con palabras de la misma familia (verbo · sustantivo · adjetivo). |
| u8 p.91 2A | Mira el mapa de la predicción del tiempo en Argentina y observa el cuadro de comunicación. Completa el texto… | Completa la previsión del tiempo de Argentina con los siguientes conectores. |
| u8 p.179 3 | Completa la previsión del tiempo de la provincia de Córdoba, en Argentina, con los siguientes conectores. Des… | Completa la previsión del tiempo con los siguientes conectores. |
| u8 p.180 4 | Forma frases con los siguientes conectores. | Completa las frases con los siguientes conectores. |
| u8 p.92 2B | Lee el primer párrafo 1. ¿Cuáles son los dos adjetivos positivos y cuáles los dos negativos mencionados? […] | ¿Estos adjetivos son positivos o negativos? |
| u8 p.93 2E | Lee el párrafo 4 y completa las frases utilizando las palabras del texto. […] | Lee el texto y completa las frases con sus palabras. […] |
| u8 p.93 2F | Lee el párrafo 5 y elige el significado de cada palabra. | Elige el significado de cada palabra. |
| u8 p.93 4A | ¿Sabes cómo se dicen los colores en español? Escribe los nombres. Puedes utilizar el diccionario o consultar… | ¿Cómo se dicen estos colores en español? |
| u8 p.95 5 | ¿Qué ocurre con el verbo poder en este fragmento de la conversación de Yanina y Antonio? Mira el cuadro de gr… | Completa con el verbo poder. Antonio es español y dice tú; Yanina es argentina y dice vos. |
| u8 p.183 14 | Mira las fotos. Todas estas cosas se dicen de forma diferente en España y Argentina. Señala qué dice un argen… | ¿Quién lo dice: un argentino (A) o un español (E)? |
| u8 p.183 17 | Completa el crucigrama con palabras de la unidad. | ¿Qué palabra es? |
| u9 p.188 5 | ¿Qué saben hacer estas personas? | ¿Qué saben hacer estas personas? Escribe sabe + infinitivo. |
| u9 p.188 6 | Completa con los verbos saber o conocer. Después, escucha y comprueba. | Completa con los verbos saber o conocer. |
| u9 p.188 7 | Construye frases en tu cuaderno como la del ejemplo. | Construye frases como la del ejemplo. |
| u9 p.190 17 | Cada ciudad y cada país tienen formas diferentes de escribir una dirección. Observa esta tarjeta de un ciudad… | Lee la tarjeta de un ciudadano mexicano y completa el texto. […] |

## 7. English versions

Written by Claude, so they need a look like the answers do. The Spanish field has no suffix, its English version ends in `_en`.

| Where | Fields |
|---|---|
| Units and lessons | `title`, `goals` |
| Concepts | `id`, `title`, `explanation`, `rules[].text`, `rules[].examples` |
| Word groups | `id`, `topic`, `rules[].text`, `rules[].examples`; each word has `es` and `en` |
| Exercises | `instruction`, `example` |
| Items | `text` |

- `text_en` of an item is its meaning **with the first accepted answer filled in**, so it can give the answer away. Show it after
  the learner has answered.
- `options`, `answers` and `word_bank` are not translated: they are the language being practised.
- `transformed` and `skipped` are notes for us and were in English already.

## 8. Words

**Words from grammar.** The book teaches *ella*, *ir* or *dónde* only as grammar, so they were in no word list. Concepts now have
`words`: the words they are about, in dictionary form. 245 are new; the others were already in a word group.

- **In:** closed sets (pronouns, question words, connectors, prepositions of place, frequency), verbs that follow the pattern
  of the concept, and set phrases it teaches (*tener razón*, *de postre*).
- **Not in:** conjugated forms (*voy*), articles, object and reflexive pronouns (*lo, me, se*), and nouns that only occur in
  example sentences. *vos* is left out because the target variety is Spain.
- **Source:** every new word occurs in the book text of this file. Most come from the concept's own rules and answers. Ten come from
  elsewhere: `trabajar`, `viajar`, `buscar`, `beber`, `leer`, `quedarse` and `relajarse` are listed under the pattern they
  follow; `por-que`, `todos-los-dias` and `por-ultimo` under the set they belong to.

**Ids.** Every word has a frozen `id`. A word in several places has the same `id`, `es` and `en` everywhere and is learned once.

**Merged: 22 words that are in two or more groups.** 16 were printed in the same form, such as *la mesa* and *comer*. The other six are
five colours and *inglés*, changed to one form (table). *la cocina* is also printed twice but stays two words: `cocina` (kitchen) and
`cocina-aparato` (cooker).

| Group | Printed | Now |
|---|---|---|
| `voc-los-ojos` | azules, castaños, grises, negros, verdes | azul, castaño, gris, negro/-a, verde |
| `voc-el-pelo` | negro | negro/-a |
| `voc-asignaturas` | Inglés | el inglés |

**Split: countries and nationalities.** The book prints *Alemania: alemán/-ana* as one entry. In `voc-paises-y-nacionalidades` the 42
entries are now 84 words, each country followed by its nationality, because one is a noun and the other an adjective.

**English glosses with a hint**, because two words shared one: *corto* (not long) and *bajo* (not tall), *jugar* (a game or sport) and
*tocar* (an instrument), *Teatro* (school subject) and *la película dramática* (film),
*el alemán* (language) and *alemán/-ana* (nationality), and the same for the other seven languages that share a name with a nationality.
