# Diverso 1: concept statistics

Generated from `diverso1-enhanced.json` by `scripts/concept_stats.py`. Do not edit; run the script again after changing the JSON.

**How to read the numbers**

- **Gap** = one answer the learner gives. An item can have several; an item without `___` counts as one.
- **Main gap** of a concept = a gap where it is the first target, so the answer counts as evidence for it. Every gap has at most one main concept.
- **Exercises** of a concept = exercises with at least one main gap for it. One exercise can count for several concepts, so these do not add up to the number of exercises.
- **Picked** = the answer is among the options or in the word bank. **Typed** = the learner writes it.
- **Guess chance** = accepted answers ÷ choices. In averages per concept a typed gap counts as 0%.
- **Lesson** 4.2 = unit 4, second lesson (names in section 7).

**Contents:** [1. Overview](#1-overview) · [2. What needs attention](#2-what-needs-attention) · [3. All concepts](#3-all-concepts) · [4. Exercise types per concept](#4-exercise-types-per-concept) · [5. Where each concept is practised](#5-where-each-concept-is-practised) · [6. Concepts practised together](#6-concepts-practised-together) · [7. Lessons](#7-lessons) · [8. Word groups](#8-word-groups) · [9. Words taught by concepts](#9-words-taught-by-concepts) · [10. Every concept in detail](#10-every-concept-in-detail)

## 1. Overview

|  | Count | Notes |
|---|---:|---|
| Concepts | 80 | 64 tracked by BKT, 16 content only |
| Rules | 298 | 737 examples |
| Exercises | 156 | 52 also practise a word group |
| Items | 1,240 | one sentence or question |
| Gaps | 1,392 | 1,018 practise a concept, 374 only vocabulary or nothing listed |
| Typed gaps | 566 | 41% of all gaps; the rest are picked from choices |
| Gaps for tracked concepts | 925 | average 14.5 per tracked concept, median 13 |
| Gaps needing 2 or more concepts | 66 |  |
| Word groups | 53 |  |
| Words | 887 | 642 in word groups, 245 only in concepts; each counted once |

### How much practice the concepts have

Number of concepts by their number of main gaps.

| Main gaps | Tracked | Content only | All |
|---|---:|---:|---:|
| none |  | 9 | 9 |
| 1–4 | 10 |  | 10 |
| 5–9 | 16 | 1 | 17 |
| 10–19 | 22 | 5 | 27 |
| 20–49 | 14 | 1 | 15 |
| 50 or more | 2 |  | 2 |

### By kind

| Kind | Concepts | Tracked | Exercises | Main gaps | Gaps per concept |
|---|---:|---:|---:|---:|---:|
| grammar | 57 | 55 | 96 | 779 | 13.7 |
| communication | 8 |  | 11 | 52 | 6.5 |
| vocabulary | 5 | 5 | 15 | 92 | 18.4 |
| pronunciation | 10 | 4 | 9 | 95 | 9.5 |

### By exercise type

| Type | Exercises | Items | Gaps | Typed | Picked | Guess chance when picked | Concepts practised |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gap fill | 87 | 553 | 705 | 390 | 315 | 25% | 53 |
| Multiple choice | 22 | 247 | 247 |  | 247 | 36% | 55 |
| Matching | 3 | 18 | 18 |  | 18 | 20% | 1 |
| Transform | 13 | 120 | 120 | 120 |  | – | 19 |
| Classify | 22 | 234 | 234 |  | 234 | 42% | 14 |
| Short answer | 9 | 68 | 68 | 56 | 12 | 8% | 11 |

Allowed by the schema but not used in this book: word order.

### By unit

| Unit | English | New concepts | Tracked | Exercises | Items | Gaps | Gaps on older units | New words |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1. Identidad | Identity | 18 | 15 | 28 | 212 | 261 |  | 235 |
| 2. Relaciones | Relationships | 7 | 6 | 18 | 122 | 137 | 31 | 81 |
| 3. Hábitat | Habitat | 9 | 9 | 16 | 134 | 151 |  | 96 |
| 4. Hábitos | Habits | 12 | 9 | 11 | 105 | 127 | 28 | 120 |
| 5. Competición | Competition | 7 | 7 | 21 | 188 | 200 | 19 | 77 |
| 6. Nutrición | Nutrition | 6 | 3 | 15 | 138 | 144 | 20 | 86 |
| 7. Diversión | Fun | 7 | 5 | 15 | 111 | 117 | 34 | 55 |
| 8. Clima | Climate | 6 | 4 | 14 | 87 | 92 | 17 | 55 |
| 9. Viajes | Travel | 8 | 6 | 18 | 143 | 163 | 22 | 82 |
| **Total** |  | **80** | **64** | **156** | **1,240** | **1,392** | **171** | **887** |

## 2. What needs attention

The first four lists cover tracked concepts, because only they need evidence.

**Fewer than 5 main gaps (10).** Too little to estimate mastery; write or generate exercises for these first.

- `expresar-preferencia` (6.1): 1 gap
- `marcadores-futuro` (7.1): 1 gap
- `por-para` (9.2): 1 gap
- `ser-estar` (3.2): 2 gaps, and helps in 2 more
- `deseo-intencion` (7.1): 2 gaps
- `describir-personas` (2.2): 3 gaps
- `estar` (3.2): 3 gaps, and helps in 3 more
- `igualdad` (8.3): 3 gaps
- `frecuencia` (4.2): 4 gaps
- `ir-a-infinitivo` (7.1): 4 gaps

**Practised in a single exercise (6).** A learner who has done it has nothing left to practise with.

- `plural-sustantivos` (1.1): 8 gaps, all in `p131-2`
- `y-e` (1.3): 6 gaps, all in `p127-25`
- `negacion` (2.3): 5 gaps, all in `p135-22`
- `r-rr` (3.3): 17 gaps, all in `p45-4a`
- `c-z` (7.3): 12 gaps, all in `p174-18`
- `doble-negacion` (9.1): 7 gaps, all in `p188-7`

**Never typed, only picked from choices (15).** Right answers say less, because they can be guessed.

- `articulo-determinado` (1.1): 44 gaps, average guess chance 27%
- `y-e` (1.3): 6 gaps, average guess chance 50%
- `conectores-y-tambien-o-pero` (2.3): 21 gaps, average guess chance 27%
- `muy-mucho` (3.1): 17 gaps, average guess chance 25%
- `porque-para` (3.1): 14 gaps, average guess chance 48%
- `alguno-ninguno` (3.2): 16 gaps, average guess chance 20%
- `r-rr` (3.3): 17 gaps, average guess chance 50%
- `situar-en-el-tiempo` (4.1): 8 gaps, average guess chance 33%
- `jugar-practicar` (5.1): 11 gaps, average guess chance 62%
- `poder-infinitivo` (5.1): 5 gaps, average guess chance 36%
- `contrastar-gustos` (5.2): 7 gaps, average guess chance 48%
- `obligacion-opcion` (5.3): 6 gaps, average guess chance 44%
- `g-j` (5.3): 29 gaps, average guess chance 50%
- `c-z` (7.3): 12 gaps, average guess chance 50%
- `conectores-ademas-aunque` (8.1): 9 gaps, average guess chance 25%

**Never the main concept again after the unit that teaches it (34 of 58, last unit left out).** Reviews of these need new exercises: `tu-usted`, `llamarse`, `nacionalidades`, `fechas`, `y-e`, `posesivos-varios-poseedores`, `demostrativos`, `describir-personas`, `negacion`, `articulo-indeterminado`, `hay`, `porque-para`, `ser-estar`, `alguno-ninguno`, `r-rr`, `las-horas`, `verbos-reflexivos`, `presente-ir`, `jugar-practicar`, `numeros-100`, `contrastar-gustos`, `obligacion-opcion`, `g-j`, `expresar-preferencia`, `impersonal-se`, `pronombres-od`, `ir-a-infinitivo`, `deseo-intencion`, `marcadores-futuro`, `c-z`, `hablar-del-tiempo`, `conectores-ademas-aunque`, `comparativos`, `igualdad`.

**No exercise at all (9).** All are content only, so this is expected: `direcciones-electronicas`, `entonacion-interrogativa`, `sonidos-juntos`, `conectores-temporales`, `correo-informal`, `letras-no-pronuncian`, `pronombres-oi`, `ll-y`, `dar-direcciones`.

**Items that practise no concept and no word group.** They need a target, or can be removed.

- `p93-2f` (8.2): 3 of 3 items – *Choose the meaning of each word.*
- `p183-14` (8.3): 8 of 8 items – *Who says it: an Argentinian (A) or a Spaniard (E)?*
- `p189-10` (9.1): 5 of 5 items – *Match the words in the two columns. There is more than one possibility.*

## 3. All concepts

In learning order. *Helps in* = gaps where the concept is needed but is not the main one.

| # | Concept | English | Kind | Tracked | Lesson | Pages | Rules | Examples | Words | Exercises | Main gaps | Helps in | Typed | Picked | Avg. guess |
|---:|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `pronombres-sujeto` | Subject pronouns | grammar | yes | 1.1 | 112 | 4 | 8 | 9 | 3 | 15 |  | 4 | 11 | 12% |
| 2 | `articulo-determinado` | Definite article and noun gender (el, la, los, las) | grammar | yes | 1.1 | 20, 111 | 7 | 10 |  | 4 | 44 |  |  | 44 | 27% |
| 3 | `plural-sustantivos` | Plural of nouns | grammar | yes | 1.1 | 20, 111 | 5 | 6 |  | 1 | 8 | 5 | 8 |  | 0% |
| 4 | `tu-usted` | Informal and formal 'you' | grammar | yes | 1.1 | 21, 112 | 3 | 6 | 2 | 4 | 10 | 1 | 4 | 6 | 26% |
| 5 | `llamarse` | To be called (saying your name) | grammar | yes | 1.1 | 21 | 2 | 6 | 1 | 6 | 10 | 6 | 8 | 2 | 6% |
| 6 | `ser` | Present of ser (to be) | grammar | yes | 1.1 | 21, 113 | 2 | 6 | 1 | 10 | 30 | 5 | 25 | 5 | 5% |
| 7 | `nacionalidades` | Adjectives of nationality | grammar | yes | 1.1 | 21 | 4 | 4 |  | 6 | 50 |  | 47 | 3 | 2% |
| 8 | `informacion-personal` | Giving and asking for personal details | communication | – | 1.2 | 21, 22 | 2 | 6 | 3 | 2 | 6 |  |  | 6 | 17% |
| 9 | `tener` | Present of tener (to have) | grammar | yes | 1.2 | 22, 113 | 2 | 12 | 1 | 9 | 14 | 1 | 9 | 5 | 10% |
| 10 | `fechas` | Dates | vocabulary | yes | 1.2 | 22 | 2 | 13 |  | 2 | 12 |  | 11 | 1 | 3% |
| 11 | `posesivos-un-poseedor` | Possessives: my, your, his/her | grammar | yes | 1.2 | 22, 111 | 3 | 8 | 3 | 6 | 16 | 3 | 5 | 11 | 16% |
| 12 | `numeros-0-100` | Numbers from 0 to 100 | vocabulary | yes | 1.2 | 23, 110, 111 | 2 | 4 |  | 6 | 28 |  | 28 |  | 0% |
| 13 | `direcciones-electronicas` | Email and social media addresses | communication | – | 1.2 | 23 | 3 | 2 | 3 | 0 | 0 |  |  |  | – |
| 14 | `presente-ar` | Present tense: regular -ar verbs | grammar | yes | 1.3 | 24, 113 | 7 | 12 | 11 | 11 | 26 | 7 | 9 | 17 | 27% |
| 15 | `presente-er-ir` | Present tense: regular -er and -ir verbs | grammar | yes | 1.3 | 24, 113 | 2 | 12 | 7 | 10 | 24 |  | 20 | 4 | 6% |
| 16 | `y-e` | Y becomes e before an i sound | pronunciation | yes | 1.3 | 24 | 1 | 2 | 1 | 1 | 6 |  |  | 6 | 50% |
| 17 | `interrogativos` | Question words | grammar | yes | 1.3 | 25, 113 | 8 | 12 | 8 | 5 | 21 |  | 18 | 3 | 5% |
| 18 | `entonacion-interrogativa` | Question intonation and punctuation | pronunciation | – | 1.3 | 25 | 4 | 12 |  | 0 | 0 |  |  |  | – |
| 19 | `posesivos-varios-poseedores` | Possessives: our, your (plural), their | grammar | yes | 2.1 | 30, 111 | 2 | 6 | 3 | 4 | 10 | 1 | 4 | 6 | 12% |
| 20 | `demostrativos` | This, that, that over there | grammar | yes | 2.1 | 31, 111 | 4 | 6 | 3 | 4 | 16 |  | 12 | 4 | 8% |
| 21 | `describir-personas` | Describing people: ser, tener, llevar | grammar | yes | 2.2 | 32, 34 | 12 | 29 | 9 | 1 | 3 |  | 3 |  | 0% |
| 22 | `concordancia-adjetivos` | Adjective agreement | grammar | yes | 2.2 | 33, 93, 111 | 7 | 13 |  | 4 | 23 |  | 12 | 11 | 16% |
| 23 | `sonidos-juntos` | Linking sounds between words | pronunciation | – | 2.2 | 33 | 1 | 2 |  | 0 | 0 |  |  |  | – |
| 24 | `negacion` | Saying no | grammar | yes | 2.3 | 35, 116 | 2 | 2 | 1 | 1 | 5 |  | 5 |  | 0% |
| 25 | `conectores-y-tambien-o-pero` | And, also, or, but | grammar | yes | 2.3 | 35, 115 | 4 | 8 | 4 | 6 | 21 |  |  | 21 | 27% |
| 26 | `articulo-indeterminado` | Indefinite article (un, una, unos, unas) | grammar | yes | 3.1 | 40, 111 | 3 | 6 |  | 3 | 21 | 11 | 8 | 13 | 16% |
| 27 | `hay` | There is / there are | grammar | yes | 3.1 | 40, 114 | 2 | 3 | 1 | 3 | 16 |  | 10 | 6 | 12% |
| 28 | `muy-mucho` | Very, much/many, few | grammar | yes | 3.1 | 41, 43, 112 | 12 | 25 | 7 | 4 | 17 |  |  | 17 | 25% |
| 29 | `porque-para` | Because and in order to | grammar | yes | 3.1 | 41, 115, 116 | 2 | 3 | 2 | 2 | 14 |  |  | 14 | 48% |
| 30 | `estar` | Present of estar (to be) | grammar | yes | 3.2 | 42, 113, 115 | 3 | 17 | 2 | 3 | 3 | 3 | 1 | 2 | 22% |
| 31 | `ser-estar` | Choosing between ser and estar | grammar | yes | 3.2 | 114, 115 | 8 | 17 | 2 | 1 | 2 | 2 |  | 2 | 33% |
| 32 | `alguno-ninguno` | Some, any, none | grammar | yes | 3.2 | 43, 112 | 4 | 7 | 2 | 2 | 16 |  |  | 16 | 20% |
| 33 | `marcadores-lugar` | Prepositions of place | grammar | yes | 3.3 | 45, 116 | 8 | 14 | 10 | 3 | 8 |  | 2 | 6 | 25% |
| 34 | `r-rr` | Spelling and sound of r and rr | pronunciation | yes | 3.3 | 45, 110 | 6 | 14 |  | 1 | 17 |  |  | 17 | 50% |
| 35 | `las-horas` | Telling the time | vocabulary | yes | 4.1 | 50 | 1 | 7 | 5 | 3 | 15 |  | 13 | 2 | 4% |
| 36 | `situar-en-el-tiempo` | Saying when something happens | grammar | yes | 4.1 | 50, 53, 116 | 8 | 12 | 10 | 2 | 8 |  |  | 8 | 33% |
| 37 | `verbos-reflexivos` | Reflexive verbs | grammar | yes | 4.1 | 51, 114 | 5 | 12 | 8 | 4 | 18 | 7 | 7 | 11 | 28% |
| 38 | `presente-ir` | Present of ir (to go) | grammar | yes | 4.1 | 51, 113 | 1 | 6 | 1 | 5 | 8 |  | 5 | 3 | 17% |
| 39 | `presente-yo-irregular` | Verbs with an irregular yo form | grammar | yes | 4.1 | 51, 54, 101, 113 | 7 | 36 | 14 | 5 | 5 | 11 | 3 | 2 | 20% |
| 40 | `presente-e-ie` | Stem-changing verbs: e > ie | grammar | yes | 4.2 | 53, 70, 74, 80, 113 | 6 | 24 | 10 | 7 | 15 |  | 12 | 3 | 7% |
| 41 | `presente-o-ue` | Stem-changing verbs: o > ue | grammar | yes | 4.2 | 51, 53, 70, 113 | 5 | 18 | 12 | 8 | 24 | 1 | 18 | 6 | 12% |
| 42 | `presente-e-i` | Stem-changing verbs: e > i | grammar | yes | 4.2 | 53, 73, 113 | 4 | 12 | 9 | 8 | 18 |  | 15 | 3 | 7% |
| 43 | `frecuencia` | How often | grammar | yes | 4.2 | 53, 71, 116 | 4 | 12 | 15 | 2 | 4 |  |  | 4 | 33% |
| 44 | `conectores-temporales` | Ordering events: first, then, afterwards | communication | – | 4.2 | 52, 116 | 2 | 2 | 5 | 0 | 0 |  |  |  | – |
| 45 | `correo-informal` | Writing an informal email | communication | – | 4.2 | 53 | 2 | 4 | 4 | 0 | 0 |  |  |  | – |
| 46 | `letras-no-pronuncian` | Silent letters: h and u | pronunciation | – | 4.3 | 54, 110 | 2 | 7 |  | 0 | 0 |  |  |  | – |
| 47 | `jugar-practicar` | Which verb to use with a sport | grammar | yes | 5.1 | 60 | 3 | 3 | 4 | 2 | 11 |  |  | 11 | 62% |
| 48 | `poder-infinitivo` | Can: possibility and permission | grammar | yes | 5.1 | 60, 115 | 2 | 1 | 1 | 4 | 5 |  |  | 5 | 36% |
| 49 | `numeros-100` | Numbers above 100 | vocabulary | yes | 5.1 | 61, 110, 111 | 5 | 27 | 10 | 4 | 23 |  | 21 | 2 | 3% |
| 50 | `gustar` | Gustar and similar verbs | grammar | yes | 5.2 | 62, 80, 114 | 9 | 23 | 5 | 9 | 52 |  | 10 | 42 | 33% |
| 51 | `contrastar-gustos` | Me too, me neither | grammar | yes | 5.2 | 63, 114 | 2 | 2 | 2 | 2 | 7 |  |  | 7 | 48% |
| 52 | `obligacion-opcion` | Obligation: tener que and es necesario | grammar | yes | 5.3 | 64, 115 | 2 | 6 | 5 | 2 | 6 |  |  | 6 | 44% |
| 53 | `g-j` | Sound of g and j | pronunciation | yes | 5.3 | 65, 110 | 3 | 6 |  | 2 | 29 |  |  | 29 | 50% |
| 54 | `expresar-preferencia` | What I like most and least | grammar | yes | 6.1 | 70 | 2 | 4 | 4 | 1 | 1 |  |  | 1 | 33% |
| 55 | `impersonal-se` | Impersonal se: what people do | grammar | yes | 6.2 | 72, 73, 114 | 2 | 10 | 2 | 2 | 9 |  | 8 | 1 | 4% |
| 56 | `en-el-restaurante` | At the restaurant | communication | – | 6.3 | 74 | 3 | 9 | 10 | 3 | 12 |  | 1 | 11 | 19% |
| 57 | `pronombres-od` | Direct object pronouns (lo, la, los, las) | grammar | yes | 6.3 | 74, 112 | 2 | 4 |  | 4 | 18 |  | 10 | 8 | 15% |
| 58 | `pronombres-oi` | Indirect object pronouns | grammar | – | 6.3 | 112 | 2 | 2 |  | 0 | 0 |  |  |  | – |
| 59 | `digrafos-ch-ll` | The letter pairs ch and ll | pronunciation | – | 6.3 | 75, 110 | 2 | 4 |  | 1 | 12 |  |  | 12 | 50% |
| 60 | `proponer-invitar` | Suggesting, inviting, accepting and refusing | communication | – | 7.1 | 80, 82, 115 | 8 | 24 | 10 | 4 | 20 |  |  | 20 | 29% |
| 61 | `ir-a-infinitivo` | Going to: plans | grammar | yes | 7.1 | 81, 115 | 1 | 1 | 1 | 1 | 4 |  | 4 |  | 0% |
| 62 | `deseo-intencion` | Wanting, preferring, feeling like | grammar | yes | 7.1 | 81, 115 | 1 | 3 | 3 | 1 | 2 |  |  | 2 | 33% |
| 63 | `marcadores-futuro` | Future time expressions | grammar | yes | 7.1 | 81 | 1 | 3 | 4 | 1 | 1 |  |  | 1 | 33% |
| 64 | `condicion-si` | If + present | grammar | yes | 7.2 | 82, 115 | 1 | 3 | 4 | 2 | 9 |  | 3 | 6 | 11% |
| 65 | `opinion-acuerdo` | Giving opinions, agreeing and disagreeing | communication | – | 7.3 | 84 | 4 | 12 | 7 | 3 | 14 |  |  | 14 | 29% |
| 66 | `c-z` | Spelling and sound of c and z | pronunciation | yes | 7.3 | 84, 110 | 4 | 11 |  | 1 | 12 |  |  | 12 | 50% |
| 67 | `hablar-del-tiempo` | Talking about the weather | grammar | yes | 8.1 | 90, 114 | 7 | 14 | 2 | 2 | 5 |  | 1 | 4 | 27% |
| 68 | `conectores-ademas-aunque` | Besides and although | grammar | yes | 8.1 | 91, 115 | 2 | 3 | 2 | 5 | 9 | 1 |  | 9 | 25% |
| 69 | `comparativos` | Comparing: more than, less than | grammar | yes | 8.3 | 52, 94, 116 | 7 | 10 | 8 | 2 | 8 |  | 5 | 3 | 12% |
| 70 | `igualdad` | Comparing: as… as, the same | grammar | yes | 8.3 | 94, 116 | 3 | 4 | 4 | 2 | 3 |  |  | 3 | 26% |
| 71 | `ll-y` | Sound of ll and y | pronunciation | – | 8.3 | 95, 110 | 2 |  |  | 0 | 0 |  |  |  | – |
| 72 | `voseo` | Vos instead of tú (Argentina and other countries) | grammar | – | 8.3 | 95, 113 | 1 | 5 |  | 4 | 10 |  | 3 | 7 | 33% |
| 73 | `saber-conocer` | To know: saber and conocer | grammar | yes | 9.1 | 101 | 2 | 6 | 7 | 4 | 31 | 1 | 28 | 3 | 3% |
| 74 | `doble-negacion` | Neither… nor | grammar | yes | 9.1 | 101 | 1 | 1 | 1 | 1 | 7 |  | 7 |  | 0% |
| 75 | `dar-direcciones` | Asking for and giving directions | communication | – | 9.2 | 102, 116 | 4 | 9 | 7 | 0 | 0 |  |  |  | – |
| 76 | `numeros-ordinales` | Ordinal numbers: first, second… | vocabulary | yes | 9.2 | 102, 103 | 3 | 15 |  | 3 | 14 |  | 7 | 7 | 24% |
| 77 | `abreviaturas` | Abbreviations in addresses | pronunciation | – | 9.2 | 103 | 2 | 13 |  | 3 | 19 |  | 13 | 6 | 5% |
| 78 | `por-para` | Por and para | grammar | yes | 9.2 | 103, 115, 116 | 4 | 9 | 2 | 1 | 1 |  |  | 1 | 33% |
| 79 | `preterito-perfecto` | Present perfect | grammar | yes | 9.3 | 104, 105, 115 | 10 | 15 | 7 | 4 | 23 |  | 19 | 4 | 6% |
| 80 | `participios-irregulares` | Irregular participles | grammar | yes | 9.3 | 104, 115 | 1 | 10 | 10 | 3 | 14 |  | 13 | 1 | 2% |

## 4. Exercise types per concept

Exercises, with main gaps in brackets: `3 (24)` = 24 gaps in 3 exercises.

| Concept | Gap fill | Multiple choice | Matching | Transform | Classify | Short answer | Types |
|---|---:|---:|---:|---:|---:|---:|---:|
| `pronombres-sujeto` | 3 (15) |  |  |  |  |  | 1 |
| `articulo-determinado` | 3 (42) | 1 (2) |  |  |  |  | 2 |
| `plural-sustantivos` | 1 (8) |  |  |  |  |  | 1 |
| `tu-usted` | 2 (5) | 2 (5) |  |  |  |  | 2 |
| `llamarse` | 4 (7) | 1 (1) |  |  |  | 1 (2) | 3 |
| `ser` | 6 (25) | 3 (4) |  |  |  | 1 (1) | 3 |
| `nacionalidades` | 5 (48) | 1 (2) |  |  |  |  | 2 |
| `informacion-personal` | 1 (5) | 1 (1) |  |  |  |  | 2 |
| `tener` | 5 (10) | 2 (2) |  | 1 (1) | 1 (1) |  | 4 |
| `fechas` |  | 1 (1) |  | 1 (11) |  |  | 2 |
| `posesivos-un-poseedor` | 3 (11) | 2 (4) |  |  |  | 1 (1) | 3 |
| `numeros-0-100` | 4 (17) |  |  | 2 (11) |  |  | 2 |
| `direcciones-electronicas` |  |  |  |  |  |  | 0 |
| `presente-ar` | 5 (8) | 3 (6) |  | 1 (2) | 2 (10) |  | 4 |
| `presente-er-ir` | 6 (19) | 1 (1) |  | 1 (2) | 2 (2) |  | 4 |
| `y-e` | 1 (6) |  |  |  |  |  | 1 |
| `interrogativos` | 1 (7) | 2 (3) |  |  |  | 2 (11) | 3 |
| `entonacion-interrogativa` |  |  |  |  |  |  | 0 |
| `posesivos-varios-poseedores` | 2 (8) | 1 (1) |  |  |  | 1 (1) | 3 |
| `demostrativos` | 3 (15) | 1 (1) |  |  |  |  | 2 |
| `describir-personas` | 1 (3) |  |  |  |  |  | 1 |
| `concordancia-adjetivos` |  | 3 (11) |  | 1 (12) |  |  | 2 |
| `sonidos-juntos` |  |  |  |  |  |  | 0 |
| `negacion` |  |  |  | 1 (5) |  |  | 1 |
| `conectores-y-tambien-o-pero` | 5 (18) | 1 (3) |  |  |  |  | 2 |
| `articulo-indeterminado` | 1 (12) | 1 (1) |  | 1 (8) |  |  | 3 |
| `hay` | 1 (3) | 1 (3) |  |  |  | 1 (10) | 3 |
| `muy-mucho` | 2 (13) | 2 (4) |  |  |  |  | 2 |
| `porque-para` | 1 (12) | 1 (2) |  |  |  |  | 2 |
| `estar` | 1 (1) | 2 (2) |  |  |  |  | 2 |
| `ser-estar` |  | 1 (2) |  |  |  |  | 1 |
| `alguno-ninguno` | 1 (13) | 1 (3) |  |  |  |  | 2 |
| `marcadores-lugar` | 1 (2) | 2 (6) |  |  |  |  | 2 |
| `r-rr` | 1 (17) |  |  |  |  |  | 1 |
| `las-horas` | 1 (7) | 1 (2) |  | 1 (6) |  |  | 3 |
| `situar-en-el-tiempo` |  | 2 (8) |  |  |  |  | 1 |
| `verbos-reflexivos` | 1 (4) | 2 (11) |  | 1 (3) |  |  | 3 |
| `presente-ir` | 1 (4) | 1 (1) |  | 1 (1) | 2 (2) |  | 4 |
| `presente-yo-irregular` | 3 (3) |  |  |  | 2 (2) |  | 2 |
| `presente-e-ie` | 3 (7) | 3 (3) |  | 1 (5) |  |  | 3 |
| `presente-o-ue` | 4 (11) |  |  | 2 (7) | 2 (6) |  | 3 |
| `presente-e-i` | 3 (9) | 1 (1) |  | 2 (6) | 2 (2) |  | 4 |
| `frecuencia` |  | 2 (4) |  |  |  |  | 1 |
| `conectores-temporales` |  |  |  |  |  |  | 0 |
| `correo-informal` |  |  |  |  |  |  | 0 |
| `letras-no-pronuncian` |  |  |  |  |  |  | 0 |
| `jugar-practicar` |  | 1 (1) |  |  | 1 (10) |  | 2 |
| `poder-infinitivo` | 1 (1) | 2 (2) |  |  | 1 (2) |  | 3 |
| `numeros-100` | 2 (14) | 1 (2) |  | 1 (7) |  |  | 3 |
| `gustar` | 3 (17) | 5 (29) |  |  | 1 (6) |  | 3 |
| `contrastar-gustos` |  | 2 (7) |  |  |  |  | 1 |
| `obligacion-opcion` |  | 1 (2) |  |  | 1 (4) |  | 2 |
| `g-j` |  |  |  |  | 2 (29) |  | 1 |
| `expresar-preferencia` |  | 1 (1) |  |  |  |  | 1 |
| `impersonal-se` | 1 (8) | 1 (1) |  |  |  |  | 2 |
| `en-el-restaurante` | 2 (8) | 1 (4) |  |  |  |  | 2 |
| `pronombres-od` | 2 (10) | 2 (8) |  |  |  |  | 2 |
| `pronombres-oi` |  |  |  |  |  |  | 0 |
| `digrafos-ch-ll` | 1 (12) |  |  |  |  |  | 1 |
| `proponer-invitar` | 1 (3) | 1 (3) |  |  | 2 (14) |  | 3 |
| `ir-a-infinitivo` | 1 (4) |  |  |  |  |  | 1 |
| `deseo-intencion` |  | 1 (2) |  |  |  |  | 1 |
| `marcadores-futuro` |  | 1 (1) |  |  |  |  | 1 |
| `condicion-si` | 1 (3) |  | 1 (6) |  |  |  | 2 |
| `opinion-acuerdo` |  | 1 (1) |  |  | 2 (13) |  | 2 |
| `c-z` | 1 (12) |  |  |  |  |  | 1 |
| `hablar-del-tiempo` |  | 1 (4) |  |  |  | 1 (1) | 2 |
| `conectores-ademas-aunque` | 4 (7) | 1 (2) |  |  |  |  | 2 |
| `comparativos` |  | 1 (3) |  |  |  | 1 (5) | 2 |
| `igualdad` | 1 (1) | 1 (2) |  |  |  |  | 2 |
| `ll-y` |  |  |  |  |  |  | 0 |
| `voseo` | 2 (8) | 1 (1) |  |  |  | 1 (1) | 3 |
| `saber-conocer` | 2 (21) | 1 (3) |  |  |  | 1 (7) | 3 |
| `doble-negacion` |  |  |  | 1 (7) |  |  | 1 |
| `dar-direcciones` |  |  |  |  |  |  | 0 |
| `numeros-ordinales` | 1 (7) | 2 (7) |  |  |  |  | 2 |
| `abreviaturas` | 1 (6) |  |  | 1 (3) |  | 1 (10) | 3 |
| `por-para` |  | 1 (1) |  |  |  |  | 1 |
| `preterito-perfecto` | 2 (12) | 1 (4) |  | 1 (7) |  |  | 3 |
| `participios-irregulares` | 1 (4) | 1 (1) |  | 1 (9) |  |  | 3 |

## 5. Where each concept is practised

Main gaps per unit. **Bold** = the unit that teaches it. *Revisited* = lessons that bring it back according to the book.

| Concept | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 | U9 | Revisited |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `pronombres-sujeto` | **12** |  |  |  |  |  | 3 |  |  |  |
| `articulo-determinado` | **26** |  |  |  |  | 18 |  |  |  | 3.1 |
| `plural-sustantivos` | **0** | 8 |  |  |  |  |  |  |  |  |
| `tu-usted` | **10** |  |  |  |  |  |  |  |  | 6.3 |
| `llamarse` | **10** |  |  |  |  |  |  |  |  |  |
| `ser` | **24** | 5 |  |  |  |  | 1 |  |  |  |
| `nacionalidades` | **50** |  |  |  |  |  |  |  |  |  |
| `informacion-personal` | **6** |  |  |  |  |  |  |  |  |  |
| `tener` | **8** | 2 |  | 3 |  |  | 1 |  |  |  |
| `fechas` | **12** |  |  |  |  |  |  |  |  |  |
| `posesivos-un-poseedor` | **8** | 8 |  |  |  |  |  |  |  |  |
| `numeros-0-100` | **23** |  |  | 2 | 3 |  |  |  |  |  |
| `direcciones-electronicas` | **0** |  |  |  |  |  |  |  |  |  |
| `presente-ar` | **8** | 1 |  | 15 | 1 |  | 1 |  |  | 4.1 |
| `presente-er-ir` | **10** | 1 |  | 7 |  |  | 1 |  | 5 | 4.1 |
| `y-e` | **6** |  |  |  |  |  |  |  |  |  |
| `interrogativos` | **15** | 6 |  |  |  |  |  |  |  |  |
| `entonacion-interrogativa` | **0** |  |  |  |  |  |  |  |  |  |
| `posesivos-varios-poseedores` |  | **10** |  |  |  |  |  |  |  |  |
| `demostrativos` |  | **16** |  |  |  |  |  |  |  |  |
| `describir-personas` |  | **3** |  |  |  |  |  |  |  | 5.2 |
| `concordancia-adjetivos` |  | **9** |  |  |  |  |  | 2 | 12 | 8.2 |
| `sonidos-juntos` |  | **0** |  |  |  |  |  |  |  |  |
| `negacion` |  | **5** |  |  |  |  |  |  |  |  |
| `conectores-y-tambien-o-pero` |  | **12** |  |  |  |  |  | 9 |  | 8.1 |
| `articulo-indeterminado` |  |  | **21** |  |  |  |  |  |  |  |
| `hay` |  |  | **16** |  |  |  |  |  |  |  |
| `muy-mucho` |  |  | **16** |  |  |  |  | 1 |  |  |
| `porque-para` |  |  | **14** |  |  |  |  |  |  | 9.2 |
| `estar` |  |  | **2** | 1 |  |  |  |  |  |  |
| `ser-estar` |  |  | **2** |  |  |  |  |  |  |  |
| `alguno-ninguno` |  |  | **16** |  |  |  |  |  |  |  |
| `marcadores-lugar` |  |  | **6** |  |  |  |  |  | 2 | 9.2 |
| `r-rr` |  |  | **17** |  |  |  |  |  |  |  |
| `las-horas` |  |  |  | **15** |  |  |  |  |  | 6.1 |
| `situar-en-el-tiempo` |  |  |  | **6** |  |  | 2 |  |  | 5.1 |
| `verbos-reflexivos` |  |  |  | **18** |  |  |  |  |  |  |
| `presente-ir` |  |  |  | **8** |  |  |  |  |  | 7.1 |
| `presente-yo-irregular` |  |  |  | **4** |  |  |  |  | 1 | 9.1 |
| `presente-e-ie` |  |  |  | **7** | 6 |  | 1 |  | 1 | 6.1, 6.3, 7.1 |
| `presente-o-ue` |  |  |  | **18** | 4 |  |  | 2 |  | 6.1 |
| `presente-e-i` |  |  |  | **13** | 5 |  |  |  |  | 6.2 |
| `frecuencia` |  |  |  | **2** |  | 2 |  |  |  | 6.1 |
| `conectores-temporales` |  |  |  | **0** |  |  |  |  |  |  |
| `correo-informal` |  |  |  | **0** |  |  |  |  |  |  |
| `letras-no-pronuncian` |  |  |  | **0** |  |  |  |  |  |  |
| `jugar-practicar` |  |  |  |  | **11** |  |  |  |  |  |
| `poder-infinitivo` |  |  |  |  | **3** |  | 1 |  | 1 |  |
| `numeros-100` |  |  |  |  | **23** |  |  |  |  |  |
| `gustar` |  |  |  |  | **29** |  | 23 |  |  | 7.1 |
| `contrastar-gustos` |  |  |  |  | **7** |  |  |  |  |  |
| `obligacion-opcion` |  |  |  |  | **6** |  |  |  |  |  |
| `g-j` |  |  |  |  | **29** |  |  |  |  |  |
| `expresar-preferencia` |  |  |  |  |  | **1** |  |  |  |  |
| `impersonal-se` |  |  |  |  |  | **9** |  |  |  |  |
| `en-el-restaurante` |  |  |  |  |  | **12** |  |  |  |  |
| `pronombres-od` |  |  |  |  |  | **18** |  |  |  |  |
| `pronombres-oi` |  |  |  |  |  | **0** |  |  |  |  |
| `digrafos-ch-ll` |  |  |  |  |  | **12** |  |  |  |  |
| `proponer-invitar` |  |  |  |  |  |  | **20** |  |  |  |
| `ir-a-infinitivo` |  |  |  |  |  |  | **4** |  |  |  |
| `deseo-intencion` |  |  |  |  |  |  | **2** |  |  |  |
| `marcadores-futuro` |  |  |  |  |  |  | **1** |  |  |  |
| `condicion-si` |  |  |  |  |  |  | **6** | 3 |  | 8.2 |
| `opinion-acuerdo` |  |  |  |  |  |  | **14** |  |  |  |
| `c-z` |  |  |  |  |  |  | **12** |  |  |  |
| `hablar-del-tiempo` |  |  |  |  |  |  |  | **5** |  |  |
| `conectores-ademas-aunque` |  |  |  |  |  |  |  | **9** |  |  |
| `comparativos` |  |  |  |  |  |  |  | **8** |  |  |
| `igualdad` |  |  |  |  |  |  |  | **3** |  |  |
| `ll-y` |  |  |  |  |  |  |  | **0** |  |  |
| `voseo` |  |  |  |  |  |  |  | **10** |  |  |
| `saber-conocer` |  |  |  |  |  |  |  |  | **31** |  |
| `doble-negacion` |  |  |  |  |  |  |  |  | **7** |  |
| `dar-direcciones` |  |  |  |  |  |  |  |  | **0** |  |
| `numeros-ordinales` |  |  |  |  |  |  |  |  | **14** |  |
| `abreviaturas` |  |  |  |  |  |  |  |  | **19** |  |
| `por-para` |  |  |  |  |  |  |  |  | **1** |  |
| `preterito-perfecto` |  |  |  |  |  |  |  |  | **23** |  |
| `participios-irregulares` |  |  |  |  |  |  |  |  | **14** |  |

## 6. Concepts practised together

Gaps that need more than one concept. A wrong answer counts against the main one, unless the error points to the other.

| Main concept | Also needs | Gaps |
|---|---|---:|
| `hay` | `articulo-indeterminado` | 11 |
| `saber-conocer` | `presente-yo-irregular` | 11 |
| `verbos-reflexivos` | `presente-ar` | 7 |
| `ser` | `llamarse` | 6 |
| `presente-e-i` | `verbos-reflexivos` | 6 |
| `tu-usted` | `ser` | 4 |
| `interrogativos` | `posesivos-un-poseedor` | 3 |
| `posesivos-varios-poseedores` | `plural-sustantivos` | 2 |
| `posesivos-un-poseedor` | `plural-sustantivos` | 2 |
| `ser-estar` | `estar` | 2 |
| `marcadores-lugar` | `ser-estar` | 2 |
| `articulo-determinado` | `plural-sustantivos` | 1 |
| `posesivos-un-poseedor` | `tu-usted` | 1 |
| `interrogativos` | `posesivos-varios-poseedores` | 1 |
| `describir-personas` | `ser` | 1 |
| `describir-personas` | `tener` | 1 |
| `presente-o-ue` | `verbos-reflexivos` | 1 |
| `poder-infinitivo` | `presente-o-ue` | 1 |
| `conectores-y-tambien-o-pero` | `conectores-ademas-aunque` | 1 |
| `hablar-del-tiempo` | `estar` | 1 |
| `poder-infinitivo` | `saber-conocer` | 1 |

## 7. Lessons

The lesson numbers used in this file, with what each lesson teaches.

| Lesson | Title | English | New concepts | New words | Exercises | Gaps |
|---|---|---|---|---:|---:|---:|
| 1.1 | La clase | Classroom | `pronombres-sujeto`, `articulo-determinado`, `plural-sustantivos`, `tu-usted`, `llamarse`, `ser`, `nacionalidades` | 120 | 13 | 126 |
| 1.2 | Datos personales | Personal details | `informacion-personal`, `tener`, `fechas`, `posesivos-un-poseedor`, `numeros-0-100`, `direcciones-electronicas` | 78 | 7 | 53 |
| 1.3 | Presentaciones | Introductions | `presente-ar`, `presente-er-ir`, `y-e`, `interrogativos`, `entonacion-interrogativa` | 37 | 6 | 56 |
| 1.4 | Chile | Chile |  |  | 1 | 7 |
| 1.5 | Autoevaluación | Self-assessment |  |  | 1 | 19 |
| 2.1 | Mi familia y mis amigos | My family and my friends | `posesivos-varios-poseedores`, `demostrativos` | 31 | 8 | 59 |
| 2.2 | Aspecto físico | Physical appearance | `describir-personas`, `concordancia-adjetivos`, `sonidos-juntos` | 33 | 3 | 18 |
| 2.3 | Carácter | Character | `negacion`, `conectores-y-tambien-o-pero` | 17 | 4 | 30 |
| 2.4 | Ecuador | Ecuador |  |  | 1 | 7 |
| 2.5 | Autoevaluación | Self-assessment |  |  | 2 | 23 |
| 3.1 | Una ciudad | A city | `articulo-indeterminado`, `hay`, `muy-mucho`, `porque-para` | 48 | 6 | 55 |
| 3.2 | Un barrio | A neighbourhood | `estar`, `ser-estar`, `alguno-ninguno` | 12 | 4 | 21 |
| 3.3 | Una casa | A house | `marcadores-lugar`, `r-rr` | 36 | 4 | 52 |
| 3.4 | Autoevaluación | Self-assessment |  |  | 2 | 23 |
| 4.1 | Actividades y horas | Activities and times | `las-horas`, `situar-en-el-tiempo`, `verbos-reflexivos`, `presente-ir`, `presente-yo-irregular` | 42 | 2 | 14 |
| 4.2 | Rutina diaria | Daily routine | `presente-e-ie`, `presente-o-ue`, `presente-e-i`, `frecuencia`, `conectores-temporales`, `correo-informal` | 59 | 7 | 84 |
| 4.3 | Horarios | Timetables | `letras-no-pronuncian` | 19 | 1 | 9 |
| 4.4 | Autoevaluación | Self-assessment |  |  | 1 | 20 |
| 5.1 | Deportes | Sports | `jugar-practicar`, `poder-infinitivo`, `numeros-100` | 60 | 10 | 87 |
| 5.2 | Gustos | Likes | `gustar`, `contrastar-gustos` | 6 | 4 | 30 |
| 5.3 | Concursos | Contests | `obligacion-opcion`, `g-j` | 11 | 6 | 63 |
| 5.4 | Costa Rica | Costa Rica |  |  |  |  |
| 5.5 | Autoevaluación | Self-assessment |  |  | 1 | 20 |
| 6.1 | Comidas y bebidas | Food and drink | `expresar-preferencia` | 27 | 1 | 18 |
| 6.2 | Hábitos alimenticios | Eating habits | `impersonal-se` | 21 | 3 | 24 |
| 6.3 | Comer fuera | Eating out | `en-el-restaurante`, `pronombres-od`, `pronombres-oi`, `digrafos-ch-ll` | 38 | 9 | 76 |
| 6.4 | Autoevaluación | Self-assessment |  |  | 2 | 26 |
| 7.1 | Hacer planes | Making plans | `proponer-invitar`, `ir-a-infinitivo`, `deseo-intencion`, `marcadores-futuro` | 29 | 4 | 28 |
| 7.2 | Invitar | Inviting | `condicion-si` | 22 | 5 | 35 |
| 7.3 | Dar opiniones | Giving opinions | `opinion-acuerdo`, `c-z` | 4 | 5 | 34 |
| 7.4 | Autoevaluación | Self-assessment |  |  | 1 | 20 |
| 8.1 | El tiempo | The weather | `hablar-del-tiempo`, `conectores-ademas-aunque` | 20 | 3 | 15 |
| 8.2 | El clima en nuestras vidas | The climate in our lives |  | 25 | 4 | 22 |
| 8.3 | El clima perfecto | The perfect climate | `comparativos`, `igualdad`, `ll-y`, `voseo` | 10 | 5 | 29 |
| 8.4 | Autoevaluación | Self-assessment |  |  | 2 | 26 |
| 9.1 | Saber viajar | Knowing how to travel | `saber-conocer`, `doble-negacion` | 39 | 7 | 60 |
| 9.2 | Descubrir | Discovering | `dar-direcciones`, `numeros-ordinales`, `abreviaturas`, `por-para` | 18 | 5 | 32 |
| 9.3 | Experiencias | Experiences | `preterito-perfecto`, `participios-irregulares` | 25 | 5 | 51 |
| 9.4 | Autoevaluación | Self-assessment |  |  | 1 | 20 |

## 8. Word groups

Vocabulary is linked per exercise, not per gap, so the gaps column counts all gaps of those exercises.

| Word group | English | Lesson | Page | Words | Exercises | Gaps | Which |
|---|---|---|---:|---:|---:|---:|---|
| `voc-saludos` | Greetings | 1.1 | 117 | 4 | 3 | 17 | `p20-2a`, `p123-7`, `p124-8` |
| `voc-despedidas` | Goodbyes | 1.1 | 117 | 5 | 2 | 27 | `p123-7`, `p128-test` |
| `voc-objetos-de-la-clase` | Classroom objects | 1.1 | 117 | 16 | 1 | 16 | `p127-28` |
| `voc-paises-y-nacionalidades` | Countries and nationalities | 1.1 | 117 | 84 | 2 | 31 | `p21-3b`, `p127-28` |
| `voc-meses-del-ano` | The months of the year | 1.2 | 117 | 12 | 2 | 23 | `p127-28`, `p27-2` |
| `voc-numeros-0-100` | Numbers from 0 to 100 | 1.2 | 110 | 48 | 0 |  |  |
| `voc-deportistas` | Sportspeople | 1.2 | 117 | 8 | 0 |  |  |
| `voc-idiomas` | Languages | 1.3 | 127 | 10 | 1 | 16 | `p127-28` |
| `voc-relaciones-familiares` | Family relationships | 2.1 | 117 | 17 | 4 | 50 | `p131-2`, `p131-5`, `p132-9`, `p136-test` |
| `voc-otras-relaciones` | Other relationships | 2.1 | 117 | 6 | 1 | 8 | `p132-9` |
| `voc-estado-civil` | Marital status | 2.1 | 117 | 3 | 2 | 27 | `p132-9`, `p136-test` |
| `voc-el-pelo` | Physical description: hair | 2.2 | 117 | 8 | 3 | 28 | `p133-13`, `p136-test`, `p137-d1-5` |
| `voc-los-ojos` | Physical description: eyes | 2.2 | 117 | 5 | 0 |  |  |
| `voc-el-tamano-y-la-altura` | Physical description: build and height | 2.2 | 117 | 6 | 2 | 9 | `p133-13`, `p137-d1-5` |
| `voc-la-apariencia` | Physical description: appearance | 2.2 | 118 | 10 | 2 | 11 | `p133-13`, `p135-18` |
| `voc-adjetivos-de-caracter` | Adjectives of character | 2.3 | 118 | 13 | 4 | 30 | `p34-1b`, `p135-18`, `p36-2`, `p175-21` |
| `voc-lugares-publicos` | Public places | 3.1 | 118 | 20 | 1 | 15 | `p142-18` |
| `voc-describir-una-ciudad` | Describing a city, a village or a neighbourhood | 3.1 | 118 | 20 | 4 | 44 | `p140-4`, `p142-18`, `p144-test`, `p175-22` |
| `voc-puntos-cardinales` | The points of the compass | 3.2 | 118 | 8 | 0 |  |  |
| `voc-partes-de-la-casa` | Parts of the house | 3.3 | 118 | 6 | 2 | 38 | `p143-20`, `p144-test` |
| `voc-muebles-y-objetos-de-la-casa` | Furniture and household objects | 3.3 | 118 | 23 | 1 | 18 | `p143-20` |
| `voc-las-horas` | Clock times | 4.1 | 118 | 4 | 0 |  |  |
| `voc-rutina-diaria` | Daily routine | 4.1 | 118 | 13 | 1 | 20 | `p152-test` |
| `voc-los-dias-de-la-semana` | The days of the week | 4.2 | 118 | 8 | 1 | 4 | `p148-11` |
| `voc-asignaturas` | School subjects | 4.3 | 118 | 16 | 0 |  |  |
| `voc-verbos-de-movimiento-tiempo-y-duracion` | Verbs of movement, time and duration | 4.3 | 118 | 8 | 1 | 20 | `p152-test` |
| `voc-deportes` | Sports | 5.1 | 119 | 15 | 8 | 81 | `p60-1b`, `p60-1c`, `p61-4`, `p155-1`, `p155-3`, `p155-4`, `p159-26`, `p160-test` |
| `voc-verbos-relacionados-con-deportes` | Verbs related to sports | 5.1 | 119 | 12 | 2 | 27 | `p155-3`, `p160-test` |
| `voc-instalaciones-deportivas` | Sports facilities | 5.1 | 119 | 9 | 2 | 32 | `p155-4`, `p160-test` |
| `voc-tipos-de-deportes` | Types of sports | 5.1 | 119 | 6 | 1 | 11 | `p60-1b` |
| `voc-acontecimientos-deportivos` | Sporting events | 5.1 | 119 | 9 | 2 | 13 | `p61-4`, `p159-26` |
| `voc-la-competicion` | Competition | 5.3 | 119 | 8 | 2 | 28 | `p157-15`, `p160-test` |
| `voc-comidas-y-bebidas` | Food and drink | 6.1 | 119 | 18 | 4 | 60 | `p166-14`, `p166-15`, `p167-17`, `p168-test` |
| `voc-las-comidas-del-dia` | Meals of the day | 6.1 | 119 | 10 | 1 | 20 | `p168-test` |
| `voc-medidas-y-cantidades` | Measures and quantities | 6.2 | 119 | 10 | 2 | 27 | `p165-10`, `p168-test` |
| `voc-cocinar` | Cooking | 6.2 | 119 | 10 | 4 | 43 | `p165-11`, `p165-12`, `p168-test`, `p169-d1-3` |
| `voc-formas-de-cocinar` | Ways of cooking | 6.3 | 119 | 7 | 2 | 30 | `p167-17`, `p168-test` |
| `voc-postres` | Desserts | 6.3 | 120 | 8 | 1 | 6 | `p166-15` |
| `voc-gastronomia-mundial` | World cuisine | 6.3 | 119 | 19 | 1 | 6 | `p166-15` |
| `voc-actividades-de-ocio` | Leisure activities | 7.1 | 120 | 17 | 4 | 38 | `p171-1`, `p172-6`, `p175-21`, `p176-test` |
| `voc-el-cine` | Cinema | 7.2 | 120 | 18 | 1 | 20 | `p176-test` |
| `voc-el-tiempo` | The weather | 8.1 | 120 | 12 | 1 | 20 | `p184-test` |
| `voc-las-estaciones` | The seasons | 8.1 | 120 | 4 | 3 | 32 | `p183-17`, `p184-test`, `p185-d1-3` |
| `voc-estados-de-animo` | Moods | 8.2 | 120 | 6 | 1 | 4 | `p92-2b` |
| `voc-tipos-de-clima` | Types of climate | 8.2 | 120 | 6 | 1 | 6 | `p185-d1-3` |
| `voc-colores` | Colours | 8.2 | 120 | 17 | 3 | 38 | `p93-4a`, `p183-17`, `p184-test` |
| `voc-tipos-de-vacaciones` | Types of holidays | 9.1 | 120 | 7 | 1 | 14 | `p187-1` |
| `voc-geografia-y-accidentes-geograficos` | Geography and landforms | 9.1 | 120 | 12 | 1 | 20 | `p192-test` |
| `voc-medios-de-transporte` | Means of transport | 9.1 | 120 | 7 | 1 | 20 | `p192-test` |
| `voc-actividades-relacionadas-con-los-viajes` | Travel activities | 9.1 | 120 | 7 | 0 |  |  |
| `voc-numeros-ordinales` | Ordinal numbers | 9.2 | 120 | 10 | 0 |  |  |
| `voc-adjetivos-de-caracter-2` | Adjectives of character | 9.3 | 120 | 14 | 2 | 27 | `p191-26`, `p192-test` |
| `voc-alojamientos` | Accommodation | 9.3 | 120 | 6 | 1 | 20 | `p192-test` |

## 9. Words taught by concepts

Words a concept is about, in dictionary form. **Bold** = taught here first; the others were already in an earlier concept or word group.

| Concept | Lesson | Words | New | Which |
|---|---|---:|---:|---|
| `pronombres-sujeto` | 1.1 | 9 | 9 | **yo**, **tú**, **usted**, **él**, **ella**, **nosotros/-as**, **vosotros/-as**, **ustedes**, **ellos/-as** |
| `tu-usted` | 1.1 | 2 |  | tú, usted |
| `llamarse` | 1.1 | 1 | 1 | **llamarse** |
| `ser` | 1.1 | 1 | 1 | **ser** |
| `informacion-personal` | 1.2 | 3 | 3 | **el nombre**, **el apellido**, **el cumpleaños** |
| `tener` | 1.2 | 1 | 1 | **tener** |
| `posesivos-un-poseedor` | 1.2 | 3 | 3 | **mi**, **tu**, **su** |
| `direcciones-electronicas` | 1.2 | 3 | 3 | **el correo electrónico**, **la arroba**, **el guion bajo** |
| `presente-ar` | 1.3 | 11 | 11 | **hablar**, **estudiar**, **escuchar**, **comprar**, **llevar**, **llegar**, **trabajar**, **viajar**, **buscar**, **desayunar**, **cenar** |
| `presente-er-ir` | 1.3 | 7 | 7 | **comprender**, **vivir**, **comer**, **beber**, **leer**, **creer**, **escribir** |
| `y-e` | 1.3 | 1 | 1 | **y** |
| `interrogativos` | 1.3 | 8 | 8 | **qué**, **cuánto/-a**, **cuál**, **dónde**, **cómo**, **cuándo**, **quién**, **por qué** |
| `posesivos-varios-poseedores` | 2.1 | 3 | 2 | **nuestro/-a**, **vuestro/-a**, su |
| `demostrativos` | 2.1 | 3 | 3 | **este/-a**, **ese/-a**, **aquel / aquella** |
| `describir-personas` | 2.2 | 9 | 6 | ser, tener, llevar, **el/la chico/-a**, **el hombre**, **el/la señor(a)**, **el/la profesor(a)**, **la persona**, **un poco** |
| `negacion` | 2.3 | 1 | 1 | **no** |
| `conectores-y-tambien-o-pero` | 2.3 | 4 | 3 | y, **también**, **o**, **pero** |
| `hay` | 3.1 | 1 | 1 | **hay** |
| `muy-mucho` | 3.1 | 7 | 7 | **muy**, **mucho/-a**, **poco/-a**, **bastante**, **demasiado/-a**, **nada**, **bien** |
| `porque-para` | 3.1 | 2 | 2 | **porque**, **para** |
| `estar` | 3.2 | 2 | 2 | **estar**, **en** |
| `ser-estar` | 3.2 | 2 |  | ser, estar |
| `alguno-ninguno` | 3.2 | 2 | 2 | **alguno/-a**, **ninguno/-a** |
| `marcadores-lugar` | 3.3 | 10 | 10 | **detrás de**, **delante de**, **debajo de**, **encima de**, **a la izquierda de**, **a la derecha de**, **en el centro de**, **entre**, **lejos de**, **cerca de** |
| `las-horas` | 4.1 | 5 | 1 | **la hora**, en punto, y cuarto, y media, menos cuarto |
| `situar-en-el-tiempo` | 4.1 | 10 | 10 | **de día**, **de noche**, **por la mañana**, **por la tarde**, **por la noche**, **de madrugada**, **al mediodía**, **sobre**, **aproximadamente**, **durante** |
| `verbos-reflexivos` | 4.1 | 8 | 2 | levantarse, ducharse, lavarse, acostarse, vestirse, llamarse, **quedarse**, **relajarse** |
| `presente-ir` | 4.1 | 1 | 1 | **ir** |
| `presente-yo-irregular` | 4.1 | 14 | 14 | **hacer**, **salir**, **conocer**, **saber**, **conducir**, **traducir**, **poner**, **traer**, **caer**, **ver**, **dar**, **venir**, **decir**, **oír** |
| `presente-e-ie` | 4.2 | 10 | 10 | **empezar**, **querer**, **merendar**, **preferir**, **entender**, **cerrar**, **pensar**, **comenzar**, **sentir**, **perder** |
| `presente-o-ue` | 4.2 | 12 | 10 | **volver**, **almorzar**, jugar, acostarse, **dormir**, **mover**, **doler**, **encontrar**, **morir**, **poder**, **recordar**, **volar** |
| `presente-e-i` | 4.2 | 9 | 8 | vestirse, **freír**, **repetir**, **reírse**, **corregir**, **pedir**, **seguir**, **sonreír**, **competir** |
| `frecuencia` | 4.2 | 15 | 15 | **siempre**, **casi siempre**, **normalmente**, **generalmente**, **a veces**, **ocasionalmente**, **casi nunca**, **nunca**, **una vez**, **dos veces**, **todos los días**, **el día**, **la semana**, **el mes**, **el año** |
| `conectores-temporales` | 4.2 | 5 | 4 | **primero**, **luego**, **después**, **por último**, durante |
| `correo-informal` | 4.2 | 4 | 4 | **querido/-a**, **el abrazo**, **el beso**, **despedirse** |
| `jugar-practicar` | 5.1 | 4 |  | jugar, practicar, hacer, entrenar |
| `poder-infinitivo` | 5.1 | 1 |  | poder |
| `numeros-100` | 5.1 | 10 | 10 | **doscientos/-as**, **trescientos/-as**, **cuatrocientos/-as**, **quinientos/-as**, **seiscientos/-as**, **setecientos/-as**, **ochocientos/-as**, **novecientos/-as**, **mil**, **un millón** |
| `gustar` | 5.2 | 5 | 5 | **gustar**, **encantar**, **interesar**, **apetecer**, **parecer** |
| `contrastar-gustos` | 5.2 | 2 | 1 | también, **tampoco** |
| `obligacion-opcion` | 5.3 | 5 | 5 | **tener que**, **necesario/-a**, **importante**, **obligatorio/-a**, **opcional** |
| `expresar-preferencia` | 6.1 | 4 | 4 | **favorito/-a**, **preferido/-a**, **más**, **menos** |
| `impersonal-se` | 6.2 | 2 | 2 | **utilizar**, **tomar** |
| `en-el-restaurante` | 6.3 | 10 | 7 | **preparar**, **desear**, llevar, traer, poner, **de primero**, **de segundo**, **de postre**, **la cuenta**, **por favor** |
| `proponer-invitar` | 7.1 | 10 | 9 | **quedar**, **invitar**, **aceptar**, **rechazar**, **pasear**, apetecer, **vale**, **de acuerdo**, **estupendo/-a**, **lo siento** |
| `ir-a-infinitivo` | 7.1 | 1 |  | ir |
| `deseo-intencion` | 7.1 | 3 | 1 | querer, preferir, **tener ganas de** |
| `marcadores-futuro` | 7.1 | 4 | 4 | **mañana**, **pasado mañana**, **próximo/-a**, **que viene** |
| `condicion-si` | 7.2 | 4 | 4 | **si**, **llamar**, **necesitar**, **contestar** |
| `opinion-acuerdo` | 7.3 | 7 | 4 | creer, pensar, parecer, **tener razón**, **estar de acuerdo**, **es verdad**, **en parte** |
| `hablar-del-tiempo` | 8.1 | 2 | 2 | **el tiempo**, **el grado** |
| `conectores-ademas-aunque` | 8.1 | 2 | 2 | **además**, **aunque** |
| `comparativos` | 8.3 | 8 | 6 | más, menos, **bueno/-a**, **mejor**, **malo/-a**, **peor**, **tarde**, **temprano** |
| `igualdad` | 8.3 | 4 | 4 | **tan**, **tanto/-a**, **como**, **mismo/-a** |
| `saber-conocer` | 9.1 | 7 | 5 | saber, conocer, **cantar**, **cocinar**, **tocar**, **enseñar**, **patinar** |
| `doble-negacion` | 9.1 | 1 | 1 | **ni** |
| `dar-direcciones` | 9.2 | 7 | 7 | **todo recto**, **al final de**, **al lado**, **aquí**, **la calle**, **perdone / perdona**, **disculpe / disculpa** |
| `por-para` | 9.2 | 2 | 1 | **por**, para |
| `preterito-perfecto` | 9.3 | 7 | 6 | **haber**, **hoy**, **esta mañana**, **alguna vez**, **muchas veces**, **varias veces**, nunca |
| `participios-irregulares` | 9.3 | 10 | 2 | hacer, decir, abrir, **romper**, ver, escribir, poner, morir, volver, **descubrir** |

Without words of their own (20): `articulo-determinado`, `plural-sustantivos`, `nacionalidades`, `fechas`, `numeros-0-100`, `entonacion-interrogativa`, `concordancia-adjetivos`, `sonidos-juntos`, `articulo-indeterminado`, `r-rr`, `letras-no-pronuncian`, `g-j`, `pronombres-od`, `pronombres-oi`, `digrafos-ch-ll`, `c-z`, `ll-y`, `voseo`, `numeros-ordinales`, `abreviaturas`.

## 10. Every concept in detail

Exercises are listed with their number of gaps for this concept. The exercise id gives the page and number in the book: `p147-3` = p. 147, exercise 3.

### Unit 1 – Identidad

#### Los pronombres personales (sujeto)

Subject pronouns · `pronombres-sujeto` · `subject-pronouns`

- **About:** grammar, tracked, lesson 1.1, p. 112; 4 rules, 8 examples
- **Words:** yo (I), tú (you (one person, informal)), usted (you (one person, formal)), él (he), ella (she), nosotros/-as (we), vosotros/-as (you (several people, informal)), ustedes (you (several people, formal)), ellos/-as (they)
- **Main gaps:** 15 in 3 exercises; 4 typed, 11 picked; 12 different answers; average guess chance 12%
  - Gap fill: `p123-5` (4), `p125-12` (8), `p172-10` (3)

#### El artículo determinado y el género

Definite article and noun gender (el, la, los, las) · `articulo-determinado` · `definite-article-and-gender`

- **About:** grammar, tracked, lesson 1.1, p. 20, 111; 7 rules, 10 examples
- **Main gaps:** 44 in 4 exercises; 0 typed, 44 picked; 4 different answers; average guess chance 27%
  - Gap fill: `p20-1a` (14), `p123-2` (10), `p70-1a` (18)
  - Multiple choice: `p128-test` (2)
- **Together with:** `plural-sustantivos` (1)
- **Revisited in:** 3.1

#### El plural de los sustantivos

Plural of nouns · `plural-sustantivos` · `noun-plurals`

- **About:** grammar, tracked, lesson 1.1, p. 20, 111; 5 rules, 6 examples
- **Main gaps:** 8 in 1 exercise; 8 typed, 0 picked; 8 different answers; average guess chance 0%
  - Gap fill: `p131-2` (8)
- **Helps in:** 5 gaps: `p128-test` (1), `p131-5` (3), `p136-test` (1)
- **Together with:** `posesivos-varios-poseedores` (2), `posesivos-un-poseedor` (2), `articulo-determinado` (1)

#### Tú y usted

Informal and formal 'you' · `tu-usted` · `informal-and-formal-you`

- **About:** grammar, tracked, lesson 1.1, p. 21, 112; 3 rules, 6 examples
- **Words:** tú (you (one person, informal)), usted (you (one person, formal))
- **Main gaps:** 10 in 4 exercises; 4 typed, 6 picked; 5 different answers; average guess chance 26%
  - Gap fill: `p20-2a` (1), `p124-9` (4)
  - Multiple choice: `p21-2c` (4), `p128-test` (1)
- **Helps in:** 1 gap: `p128-test` (1)
- **Together with:** `ser` (4), `posesivos-un-poseedor` (1)
- **Revisited in:** 6.3

#### Llamarse

To be called (saying your name) · `llamarse` · `to-be-called`

- **About:** grammar, tracked, lesson 1.1, p. 21; 2 rules, 6 examples
- **Words:** llamarse (to be called)
- **Main gaps:** 10 in 6 exercises; 8 typed, 2 picked; 8 different answers; average guess chance 6%
  - Gap fill: `p20-2a` (1), `p123-5` (4), `p123-6` (1), `p127-26` (1)
  - Multiple choice: `p128-test` (1)
  - Short answer: `p124-8` (2)
- **Helps in:** 6 gaps: `p123-6` (5), `p133-12` (1)
- **Together with:** `ser` (6)

#### Ser

Present of ser (to be) · `ser` · `ser-present`

- **About:** grammar, tracked, lesson 1.1, p. 21, 113; 2 rules, 6 examples
- **Words:** ser (to be (who or what something is))
- **Main gaps:** 30 in 10 exercises; 25 typed, 5 picked; 9 different answers; average guess chance 5%
  - Gap fill: `p20-2a` (1), `p123-5` (3), `p123-6` (10), `p124-9` (4), `p127-26` (4), `p133-12` (3)
  - Multiple choice: `p128-test` (1), `p136-test` (2), `p176-test` (1)
  - Short answer: `p124-8` (1)
- **Helps in:** 5 gaps: `p124-9` (4), `p133-12` (1)
- **Together with:** `llamarse` (6), `tu-usted` (4), `describir-personas` (1)

#### Nacionalidades

Adjectives of nationality · `nacionalidades` · `nationalities`

- **About:** grammar, tracked, lesson 1.1, p. 21; 4 rules, 4 examples
- **Main gaps:** 50 in 6 exercises; 47 typed, 3 picked; 39 different answers; average guess chance 2%
  - Gap fill: `p21-3a` (6), `p21-3b` (11), `p124-10` (24), `p124-11` (6), `p27-2` (1)
  - Multiple choice: `p128-test` (2)

#### Dar y pedir información personal

Giving and asking for personal details · `informacion-personal` · `personal-information`

- **About:** communication, content only, lesson 1.2, p. 21, 22; 2 rules, 6 examples
- **Words:** el nombre (name), el apellido (surname), el cumpleaños (birthday)
- **Main gaps:** 6 in 2 exercises; 0 typed, 6 picked; 6 different answers; average guess chance 17%
  - Gap fill: `p27-2` (5)
  - Multiple choice: `p128-test` (1)

#### Tener

Present of tener (to have) · `tener` · `tener-present`

- **About:** grammar, tracked, lesson 1.2, p. 22, 113; 2 rules, 12 examples
- **Words:** tener (to have)
- **Main gaps:** 14 in 9 exercises; 9 typed, 5 picked; 6 different answers; average guess chance 10%
  - Gap fill: `p125-15` (5), `p127-26` (2), `p36-2` (1), `p150-15` (1), `p171-2` (1)
  - Multiple choice: `p128-test` (1), `p136-test` (1)
  - Transform: `p51-4a` (1)
  - Classify: `p51-4b` (1)
- **Helps in:** 1 gap: `p133-12` (1)
- **Together with:** `describir-personas` (1)

#### Las fechas

Dates · `fechas` · `dates`

- **About:** vocabulary, tracked, lesson 1.2, p. 22; 2 rules, 13 examples
- **Main gaps:** 12 in 2 exercises; 11 typed, 1 picked; 12 different answers; average guess chance 3%
  - Multiple choice: `p128-test` (1)
  - Transform: `p125-16` (11)

#### Los posesivos (un poseedor)

Possessives: my, your, his/her · `posesivos-un-poseedor` · `possessives-one-owner`

- **About:** grammar, tracked, lesson 1.2, p. 22, 111; 3 rules, 8 examples
- **Words:** mi (my), tu (your (one person, informal)), su (his, her, its, their; your (formal))
- **Main gaps:** 16 in 6 exercises; 5 typed, 11 picked; 12 different answers; average guess chance 16%
  - Gap fill: `p126-19` (6), `p131-4` (1), `p131-5` (4)
  - Multiple choice: `p128-test` (2), `p136-test` (2)
  - Short answer: `p132-6` (1)
- **Helps in:** 3 gaps: `p132-6` (3)
- **Together with:** `interrogativos` (3), `plural-sustantivos` (2), `tu-usted` (1)

#### Números del 0 al 100

Numbers from 0 to 100 · `numeros-0-100` · `numbers-0-100`

- **About:** vocabulary, tracked, lesson 1.2, p. 23, 110, 111; 2 rules, 4 examples
- **Main gaps:** 28 in 6 exercises; 28 typed, 0 picked; 23 different answers; average guess chance 0%
  - Gap fill: `p23-2d` (5), `p126-20` (9), `p55-3b` (2), `p61-3b` (1)
  - Transform: `p23-2b` (9), `p155-6` (2)

#### Dar y pedir direcciones electrónicas

Email and social media addresses · `direcciones-electronicas` · `email-and-social-media-addresses`

- **About:** communication, content only, lesson 1.2, p. 23; 3 rules, 2 examples
- **Words:** el correo electrónico (email), la arroba (at sign (@)), el guion bajo (underscore (_))
- **Main gaps:** none

#### El presente: verbos regulares en -ar

Present tense: regular -ar verbs · `presente-ar` · `present-regular-ar`

- **About:** grammar, tracked, lesson 1.3, p. 24, 113; 7 rules, 12 examples
- **Words:** hablar (to speak, to talk), estudiar (to study), escuchar (to listen), comprar (to buy), llevar (to wear; to carry, to take), llegar (to arrive), trabajar (to work), viajar (to travel), buscar (to look for), desayunar (to have breakfast), cenar (to have dinner)
- **Main gaps:** 26 in 11 exercises; 9 typed, 17 picked; 15 different answers; average guess chance 27%
  - Gap fill: `p127-23` (4), `p127-26` (1), `p150-15` (1), `p157-15` (1), `p171-2` (1)
  - Multiple choice: `p128-test` (3), `p136-test` (1), `p152-test` (2)
  - Transform: `p51-4a` (2)
  - Classify: `p51-4b` (5), `p148-10` (5)
- **Helps in:** 7 gaps: `p51-4a` (3), `p147-3` (4)
- **Together with:** `verbos-reflexivos` (7)
- **Revisited in:** 4.1

#### El presente: verbos regulares en -er e -ir

Present tense: regular -er and -ir verbs · `presente-er-ir` · `present-regular-er-ir`

- **About:** grammar, tracked, lesson 1.3, p. 24, 113; 2 rules, 12 examples
- **Words:** comprender (to understand), vivir (to live), comer (to eat, to have lunch), beber (to drink), leer (to read), creer (to think, to believe), escribir (to write)
- **Main gaps:** 24 in 10 exercises; 20 typed, 4 picked; 21 different answers; average guess chance 6%
  - Gap fill: `p127-23` (8), `p127-26` (1), `p133-12` (1), `p147-3` (3), `p171-2` (1), `p187-4` (5)
  - Multiple choice: `p128-test` (1)
  - Transform: `p51-4a` (2)
  - Classify: `p51-4b` (1), `p148-10` (1)
- **Revisited in:** 4.1

#### Y / E

Y becomes e before an i sound · `y-e` · `y-becomes-e`

- **About:** pronunciation, tracked, lesson 1.3, p. 24; 1 rule, 2 examples
- **Words:** y (and)
- **Main gaps:** 6 in 1 exercise; 0 typed, 6 picked; 2 different answers; average guess chance 50%
  - Gap fill: `p127-25` (6)

#### Los interrogativos

Question words · `interrogativos` · `question-words`

- **About:** grammar, tracked, lesson 1.3, p. 25, 113; 8 rules, 12 examples
- **Words:** qué (what, which), cuánto/-a (how much, how many), cuál (which one, what), dónde (where), cómo (how), cuándo (when), quién (who), por qué (why)
- **Main gaps:** 21 in 5 exercises; 18 typed, 3 picked; 16 different answers; average guess chance 5%
  - Gap fill: `p125-18` (7)
  - Multiple choice: `p128-test` (2), `p136-test` (1)
  - Short answer: `p25-2a` (6), `p132-6` (5)
- **Together with:** `posesivos-un-poseedor` (3), `posesivos-varios-poseedores` (1)

#### Entonación interrogativa

Question intonation and punctuation · `entonacion-interrogativa` · `question-intonation`

- **About:** pronunciation, content only, lesson 1.3, p. 25; 4 rules, 12 examples
- **Main gaps:** none

### Unit 2 – Relaciones

#### Los posesivos (varios poseedores)

Possessives: our, your (plural), their · `posesivos-varios-poseedores` · `possessives-several-owners`

- **About:** grammar, tracked, lesson 2.1, p. 30, 111; 2 rules, 6 examples
- **Words:** nuestro/-a (our), vuestro/-a (your (several people, informal)), su (his, her, its, their; your (formal))
- **Main gaps:** 10 in 4 exercises; 4 typed, 6 picked; 9 different answers; average guess chance 12%
  - Gap fill: `p131-4` (5), `p131-5` (3)
  - Multiple choice: `p136-test` (1)
  - Short answer: `p132-6` (1)
- **Helps in:** 1 gap: `p132-6` (1)
- **Together with:** `plural-sustantivos` (2), `interrogativos` (1)

#### Los demostrativos

This, that, that over there · `demostrativos` · `demonstratives`

- **About:** grammar, tracked, lesson 2.1, p. 31, 111; 4 rules, 6 examples
- **Words:** este/-a (this), ese/-a (that), aquel / aquella (that (over there))
- **Main gaps:** 16 in 4 exercises; 12 typed, 4 picked; 8 different answers; average guess chance 8%
  - Gap fill: `p31-3` (3), `p132-7` (6), `p132-8` (6)
  - Multiple choice: `p136-test` (1)

#### Describir a una persona

Describing people: ser, tener, llevar · `describir-personas` · `describing-people`

- **About:** grammar, tracked, lesson 2.2, p. 32, 34; 12 rules, 29 examples
- **Words:** ser (to be (who or what something is)), tener (to have), llevar (to wear; to carry, to take), el/la chico/-a (boy / girl), el hombre (man), el/la señor(a) (gentleman / lady, Mr / Mrs), el/la profesor(a) (teacher), la persona (person), un poco (a bit, a little)
- **Main gaps:** 3 in 1 exercise; 3 typed, 0 picked; 3 different answers; average guess chance 0%
  - Gap fill: `p133-12` (3)
- **Together with:** `ser` (1), `tener` (1)
- **Revisited in:** 5.2

#### La concordancia: sustantivos-adjetivos

Adjective agreement · `concordancia-adjetivos` · `adjective-agreement`

- **About:** grammar, tracked, lesson 2.2, p. 33, 93, 111; 7 rules, 13 examples
- **Main gaps:** 23 in 4 exercises; 12 typed, 11 picked; 23 different answers; average guess chance 16%
  - Multiple choice: `p134-15` (6), `p136-test` (3), `p184-test` (2)
  - Transform: `p191-25` (12)
- **Revisited in:** 8.2

#### Sonidos que se pronuncian juntos

Linking sounds between words · `sonidos-juntos` · `linked-sounds`

- **About:** pronunciation, content only, lesson 2.2, p. 33; 1 rule, 2 examples
- **Main gaps:** none

#### La negación

Saying no · `negacion` · `negation`

- **About:** grammar, tracked, lesson 2.3, p. 35, 116; 2 rules, 2 examples
- **Words:** no (no, not)
- **Main gaps:** 5 in 1 exercise; 5 typed, 0 picked; 5 different answers; average guess chance 0%
  - Transform: `p135-22` (5)

#### Conectores: y, también, o, pero

And, also, or, but · `conectores-y-tambien-o-pero` · `connectors-and-also-or-but`

- **About:** grammar, tracked, lesson 2.3, p. 35, 115; 4 rules, 8 examples
- **Words:** y (and), también (also, too), o (or), pero (but)
- **Main gaps:** 21 in 6 exercises; 0 typed, 21 picked; 4 different answers; average guess chance 27%
  - Gap fill: `p35-2b` (8), `p36-2` (1), `p91-2a` (4), `p179-3` (3), `p180-4` (2)
  - Multiple choice: `p136-test` (3)
- **Together with:** `conectores-ademas-aunque` (1)
- **Revisited in:** 8.1

### Unit 3 – Hábitat

#### El artículo indeterminado

Indefinite article (un, una, unos, unas) · `articulo-indeterminado` · `indefinite-article`

- **About:** grammar, tracked, lesson 3.1, p. 40, 111; 3 rules, 6 examples
- **Main gaps:** 21 in 3 exercises; 8 typed, 13 picked; 12 different answers; average guess chance 16%
  - Gap fill: `p139-1` (12)
  - Multiple choice: `p144-test` (1)
  - Transform: `p40-2` (8)
- **Helps in:** 11 gaps: `p139-2` (10), `p144-test` (1)
- **Together with:** `hay` (11)

#### Expresar existencia: hay

There is / there are · `hay` · `there-is-there-are`

- **About:** grammar, tracked, lesson 3.1, p. 40, 114; 2 rules, 3 examples
- **Words:** hay (there is, there are)
- **Main gaps:** 16 in 3 exercises; 10 typed, 6 picked; 12 different answers; average guess chance 12%
  - Gap fill: `p145-d1-4` (3)
  - Multiple choice: `p144-test` (3)
  - Short answer: `p139-2` (10)
- **Together with:** `articulo-indeterminado` (11)

#### Muy, mucho, poco

Very, much/many, few · `muy-mucho` · `very-much-many`

- **About:** grammar, tracked, lesson 3.1, p. 41, 43, 112; 12 rules, 25 examples
- **Words:** muy (very), mucho/-a (much, many, a lot (of)), poco/-a (little, few, not much), bastante (quite; enough), demasiado/-a (too; too much, too many), nada (nothing; (not) at all), bien (well)
- **Main gaps:** 17 in 4 exercises; 0 typed, 17 picked; 6 different answers; average guess chance 25%
  - Gap fill: `p140-6` (7), `p142-14` (6)
  - Multiple choice: `p144-test` (3), `p184-test` (1)

#### Expresar causa y finalidad: porque, para

Because and in order to · `porque-para` · `because-and-in-order-to`

- **About:** grammar, tracked, lesson 3.1, p. 41, 115, 116; 2 rules, 3 examples
- **Words:** porque (because), para (for; in order to)
- **Main gaps:** 14 in 2 exercises; 0 typed, 14 picked; 2 different answers; average guess chance 48%
  - Gap fill: `p140-8` (12)
  - Multiple choice: `p144-test` (2)
- **Revisited in:** 9.2

#### Estar

Present of estar (to be) · `estar` · `estar-present`

- **About:** grammar, tracked, lesson 3.2, p. 42, 113, 115; 3 rules, 17 examples
- **Words:** estar (to be (where or how something is)), en (in, on, at)
- **Main gaps:** 3 in 3 exercises; 1 typed, 2 picked; 3 different answers; average guess chance 22%
  - Gap fill: `p150-15` (1)
  - Multiple choice: `p128-test-q6` (1), `p136-test-q19` (1)
- **Helps in:** 3 gaps: `p144-test` (2), `p184-test` (1)
- **Together with:** `ser-estar` (2), `hablar-del-tiempo` (1)

#### Ser y estar

Choosing between ser and estar · `ser-estar` · `ser-vs-estar`

- **About:** grammar, tracked, lesson 3.2, p. 114, 115; 8 rules, 17 examples
- **Words:** ser (to be (who or what something is)), estar (to be (where or how something is))
- **Main gaps:** 2 in 1 exercise; 0 typed, 2 picked; 2 different answers; average guess chance 33%
  - Multiple choice: `p144-test` (2)
- **Helps in:** 2 gaps: `p144-test` (2)
- **Together with:** `estar` (2), `marcadores-lugar` (2)

#### Alguno y ninguno

Some, any, none · `alguno-ninguno` · `some-any-none`

- **About:** grammar, tracked, lesson 3.2, p. 43, 112; 4 rules, 7 examples
- **Words:** alguno/-a (some, any), ninguno/-a (none, not any)
- **Main gaps:** 16 in 2 exercises; 0 typed, 16 picked; 8 different answers; average guess chance 20%
  - Gap fill: `p142-15` (13)
  - Multiple choice: `p144-test` (3)

#### Marcadores de lugar

Prepositions of place · `marcadores-lugar` · `prepositions-of-place`

- **About:** grammar, tracked, lesson 3.3, p. 45, 116; 8 rules, 14 examples
- **Words:** detrás de (behind), delante de (in front of), debajo de (under), encima de (on top of), a la izquierda de (to the left of), a la derecha de (to the right of), en el centro de (in the centre of), entre (between), lejos de (far from), cerca de (near, close to)
- **Main gaps:** 8 in 3 exercises; 2 typed, 6 picked; 8 different answers; average guess chance 25%
  - Gap fill: `p45-3d` (2)
  - Multiple choice: `p144-test` (4), `p192-test` (2)
- **Together with:** `ser-estar` (2)
- **Revisited in:** 9.2

#### R / RR

Spelling and sound of r and rr · `r-rr` · `r-and-rr`

- **About:** pronunciation, tracked, lesson 3.3, p. 45, 110; 6 rules, 14 examples
- **Main gaps:** 17 in 1 exercise; 0 typed, 17 picked; 2 different answers; average guess chance 50%
  - Gap fill: `p45-4a` (17)

### Unit 4 – Hábitos

#### Las horas

Telling the time · `las-horas` · `telling-the-time`

- **About:** vocabulary, tracked, lesson 4.1, p. 50; 1 rule, 7 examples
- **Words:** la hora (hour; time (on the clock)), en punto (o'clock), y cuarto (quarter past), y media (half past), menos cuarto (quarter to)
- **Main gaps:** 15 in 3 exercises; 13 typed, 2 picked; 14 different answers; average guess chance 4%
  - Gap fill: `p55-3b` (7)
  - Multiple choice: `p152-test` (2)
  - Transform: `p147-1` (6)
- **Revisited in:** 6.1

#### Situar en el tiempo

Saying when something happens · `situar-en-el-tiempo` · `time-expressions`

- **About:** grammar, tracked, lesson 4.1, p. 50, 53, 116; 8 rules, 12 examples
- **Words:** de día (by day), de noche (by night), por la mañana (in the morning), por la tarde (in the afternoon), por la noche (in the evening, at night), de madrugada (in the early hours of the morning), al mediodía (at midday), sobre (around, about (a time)), aproximadamente (approximately), durante (during)
- **Main gaps:** 8 in 2 exercises; 0 typed, 8 picked; 8 different answers; average guess chance 33%
  - Multiple choice: `p152-test` (6), `p176-test` (2)
- **Revisited in:** 5.1

#### Los verbos reflexivos

Reflexive verbs · `verbos-reflexivos` · `reflexive-verbs`

- **About:** grammar, tracked, lesson 4.1, p. 51, 114; 5 rules, 12 examples
- **Words:** levantarse (to get up), ducharse (to have a shower), lavarse (to wash (oneself)), acostarse (to go to bed), vestirse (to get dressed), llamarse (to be called), quedarse (to stay), relajarse (to relax)
- **Main gaps:** 18 in 4 exercises; 7 typed, 11 picked; 15 different answers; average guess chance 28%
  - Gap fill: `p147-3` (4)
  - Multiple choice: `p148-5` (8), `p152-test` (3)
  - Transform: `p51-4a` (3)
- **Helps in:** 7 gaps: `p51-4a` (2), `p147-3` (4), `p150-15` (1)
- **Together with:** `presente-ar` (7), `presente-e-i` (6), `presente-o-ue` (1)

#### El presente de ir

Present of ir (to go) · `presente-ir` · `ir-present`

- **About:** grammar, tracked, lesson 4.1, p. 51, 113; 1 rule, 6 examples
- **Words:** ir (to go)
- **Main gaps:** 8 in 5 exercises; 5 typed, 3 picked; 5 different answers; average guess chance 17%
  - Gap fill: `p147-3` (4)
  - Multiple choice: `p152-test` (1)
  - Transform: `p51-4a` (1)
  - Classify: `p51-4b` (1), `p148-10` (1)
- **Revisited in:** 7.1

#### Verbos irregulares en primera persona

Verbs with an irregular yo form · `presente-yo-irregular` · `present-irregular-yo`

- **About:** grammar, tracked, lesson 4.1, p. 51, 54, 101, 113; 7 rules, 36 examples
- **Words:** hacer (to do, to make), salir (to go out, to leave), conocer (to know (people, places), to meet), saber (to know (facts, how to do something)), conducir (to drive), traducir (to translate), poner (to put), traer (to bring), caer (to fall), ver (to see, to watch), dar (to give), venir (to come), decir (to say, to tell), oír (to hear)
- **Main gaps:** 5 in 5 exercises; 3 typed, 2 picked; 3 different answers; average guess chance 20%
  - Gap fill: `p147-3` (1), `p150-15` (1), `p187-4` (1)
  - Classify: `p51-4b` (1), `p148-10` (1)
- **Helps in:** 11 gaps: `p101-4` (4), `p188-6` (6), `p192-test` (1)
- **Together with:** `saber-conocer` (11)
- **Revisited in:** 9.1

#### Verbos con cambio e > ie

Stem-changing verbs: e > ie · `presente-e-ie` · `present-stem-e-ie`

- **About:** grammar, tracked, lesson 4.2, p. 53, 70, 74, 80, 113; 6 rules, 24 examples
- **Words:** empezar (to start), querer (to want), merendar (to have an afternoon snack), preferir (to prefer), entender (to understand), cerrar (to close), pensar (to think), comenzar (to start), sentir (to feel), perder (to lose)
- **Main gaps:** 15 in 7 exercises; 12 typed, 3 picked; 13 different answers; average guess chance 7%
  - Gap fill: `p150-15` (2), `p157-15` (1), `p157-20` (4)
  - Multiple choice: `p160-test` (1), `p176-test` (1), `p192-test` (1)
  - Transform: `p150-17` (5)
- **Revisited in:** 6.1, 6.3, 7.1

#### Verbos con cambio o > ue

Stem-changing verbs: o > ue · `presente-o-ue` · `present-stem-o-ue`

- **About:** grammar, tracked, lesson 4.2, p. 51, 53, 70, 113; 5 rules, 18 examples
- **Words:** volver (to return, to go back), almorzar (to have a mid-morning snack; to have lunch), jugar (to play (a game or sport)), acostarse (to go to bed), dormir (to sleep), mover (to move), doler (to hurt), encontrar (to find), morir (to die), poder (can, to be able to), recordar (to remember), volar (to fly)
- **Main gaps:** 24 in 8 exercises; 18 typed, 6 picked; 14 different answers; average guess chance 12%
  - Gap fill: `p147-3` (4), `p150-15` (1), `p157-20` (4), `p95-5` (2)
  - Transform: `p51-4a` (2), `p150-17` (5)
  - Classify: `p51-4b` (2), `p148-10` (4)
- **Helps in:** 1 gap: `p160-test` (1)
- **Together with:** `verbos-reflexivos` (1), `poder-infinitivo` (1)
- **Revisited in:** 6.1

#### Verbos con cambio e > i

Stem-changing verbs: e > i · `presente-e-i` · `present-stem-e-i`

- **About:** grammar, tracked, lesson 4.2, p. 53, 73, 113; 4 rules, 12 examples
- **Words:** vestirse (to get dressed), freír (to fry), repetir (to repeat), reírse (to laugh), corregir (to correct), pedir (to ask for, to order), seguir (to follow, to continue), sonreír (to smile), competir (to compete)
- **Main gaps:** 18 in 8 exercises; 15 typed, 3 picked; 16 different answers; average guess chance 7%
  - Gap fill: `p147-3` (4), `p150-15` (1), `p157-20` (4)
  - Multiple choice: `p160-test` (1)
  - Transform: `p51-4a` (1), `p150-17` (5)
  - Classify: `p51-4b` (1), `p148-10` (1)
- **Together with:** `verbos-reflexivos` (6)
- **Revisited in:** 6.2

#### Expresar frecuencia

How often · `frecuencia` · `frequency`

- **About:** grammar, tracked, lesson 4.2, p. 53, 71, 116; 4 rules, 12 examples
- **Words:** siempre (always), casi siempre (almost always), normalmente (normally, usually), generalmente (generally, usually), a veces (sometimes), ocasionalmente (occasionally), casi nunca (hardly ever), nunca (never), una vez (once), dos veces (twice), todos los días (every day), el día (day), la semana (week), el mes (month), el año (year)
- **Main gaps:** 4 in 2 exercises; 0 typed, 4 picked; 4 different answers; average guess chance 33%
  - Multiple choice: `p152-test` (2), `p168-test` (2)
- **Revisited in:** 6.1

#### Conectores temporales

Ordering events: first, then, afterwards · `conectores-temporales` · `sequencing-connectors`

- **About:** communication, content only, lesson 4.2, p. 52, 116; 2 rules, 2 examples
- **Words:** primero (first (before doing the rest)), luego (then, later), después (after, afterwards), por último (finally, lastly), durante (during)
- **Main gaps:** none

#### Escribir un correo electrónico informal

Writing an informal email · `correo-informal` · `informal-email`

- **About:** communication, content only, lesson 4.2, p. 53; 2 rules, 4 examples
- **Words:** querido/-a (dear), el abrazo (hug), el beso (kiss), despedirse (to say goodbye)
- **Main gaps:** none

#### Letras que no se pronuncian

Silent letters: h and u · `letras-no-pronuncian` · `silent-letters`

- **About:** pronunciation, content only, lesson 4.3, p. 54, 110; 2 rules, 7 examples
- **Main gaps:** none

### Unit 5 – Competición

#### Jugar al, hacer, practicar + deporte

Which verb to use with a sport · `jugar-practicar` · `play-do-practise-sport`

- **About:** grammar, tracked, lesson 5.1, p. 60; 3 rules, 3 examples
- **Words:** jugar (to play (a game or sport)), practicar (to practise, to do (a sport)), hacer (to do, to make), entrenar (to train)
- **Main gaps:** 11 in 2 exercises; 0 typed, 11 picked; 3 different answers; average guess chance 62%
  - Multiple choice: `p160-test` (1)
  - Classify: `p155-2` (10)

#### Poder + infinitivo

Can: possibility and permission · `poder-infinitivo` · `can-plus-infinitive`

- **About:** grammar, tracked, lesson 5.1, p. 60, 115; 2 rules, 1 example
- **Words:** poder (can, to be able to)
- **Main gaps:** 5 in 4 exercises; 0 typed, 5 picked; 4 different answers; average guess chance 36%
  - Gap fill: `p171-2` (1)
  - Multiple choice: `p160-test` (1), `p192-test` (1)
  - Classify: `p65-4a` (2)
- **Together with:** `presente-o-ue` (1), `saber-conocer` (1)

#### Números a partir del 100

Numbers above 100 · `numeros-100` · `numbers-above-100`

- **About:** vocabulary, tracked, lesson 5.1, p. 61, 110, 111; 5 rules, 27 examples
- **Words:** doscientos/-as (two hundred), trescientos/-as (three hundred), cuatrocientos/-as (four hundred), quinientos/-as (five hundred), seiscientos/-as (six hundred), setecientos/-as (seven hundred), ochocientos/-as (eight hundred), novecientos/-as (nine hundred), mil (one thousand), un millón (one million)
- **Main gaps:** 23 in 4 exercises; 21 typed, 2 picked; 23 different answers; average guess chance 3%
  - Gap fill: `p61-3a` (7), `p61-3b` (7)
  - Multiple choice: `p160-test` (2)
  - Transform: `p155-6` (7)

#### Gustar y verbos similares

Gustar and similar verbs · `gustar` · `gustar-type-verbs`

- **About:** grammar, tracked, lesson 5.2, p. 62, 80, 114; 9 rules, 23 examples
- **Words:** gustar (to like (to be pleasing)), encantar (to love (to like a lot)), interesar (to interest), apetecer (to feel like, to fancy), parecer (to seem)
- **Main gaps:** 52 in 9 exercises; 10 typed, 42 picked; 21 different answers; average guess chance 33%
  - Gap fill: `p156-11` (10), `p171-2` (1), `p172-10` (6)
  - Multiple choice: `p62-1b` (6), `p156-12` (8), `p160-test` (5), `p171-5` (8), `p176-test` (2)
  - Classify: `p172-11` (6)
- **Revisited in:** 7.1

#### Contrastar gustos

Me too, me neither · `contrastar-gustos` · `me-too-me-neither`

- **About:** grammar, tracked, lesson 5.2, p. 63, 114; 2 rules, 2 examples
- **Words:** también (also, too), tampoco (not either (me neither))
- **Main gaps:** 7 in 2 exercises; 0 typed, 7 picked; 3 different answers; average guess chance 48%
  - Multiple choice: `p156-13` (6), `p160-test` (1)

#### Expresar obligación

Obligation: tener que and es necesario · `obligacion-opcion` · `obligation`

- **About:** grammar, tracked, lesson 5.3, p. 64, 115; 2 rules, 6 examples
- **Words:** tener que (to have to), necesario/-a (necessary), importante (important), obligatorio/-a (compulsory), opcional (optional)
- **Main gaps:** 6 in 2 exercises; 0 typed, 6 picked; 4 different answers; average guess chance 44%
  - Multiple choice: `p160-test` (2)
  - Classify: `p65-4a` (4)

#### G / J

Sound of g and j · `g-j` · `g-and-j`

- **About:** pronunciation, tracked, lesson 5.3, p. 65, 110; 3 rules, 6 examples
- **Main gaps:** 29 in 2 exercises; 0 typed, 29 picked; 4 different answers; average guess chance 50%
  - Classify: `p65-5` (14), `p158-22` (15)

### Unit 6 – Nutrición

#### Expresar preferencia

What I like most and least · `expresar-preferencia` · `expressing-preference`

- **About:** grammar, tracked, lesson 6.1, p. 70; 2 rules, 4 examples
- **Words:** favorito/-a (favourite), preferido/-a (favourite), más (more, most), menos (less, least)
- **Main gaps:** 1 in 1 exercise; 0 typed, 1 picked; 1 different answer; average guess chance 33%
  - Multiple choice: `p168-test` (1)

#### Expresar impersonalidad: se

Impersonal se: what people do · `impersonal-se` · `impersonal-se`

- **About:** grammar, tracked, lesson 6.2, p. 72, 73, 114; 2 rules, 10 examples
- **Words:** utilizar (to use), tomar (to have (food or drink), to take)
- **Main gaps:** 9 in 2 exercises; 8 typed, 1 picked; 9 different answers; average guess chance 4%
  - Gap fill: `p165-12` (8)
  - Multiple choice: `p168-test` (1)

#### En el restaurante

At the restaurant · `en-el-restaurante` · `at-the-restaurant`

- **About:** communication, content only, lesson 6.3, p. 74; 3 rules, 9 examples
- **Words:** preparar (to prepare), desear (to wish, to want (formal)), llevar (to wear; to carry, to take), traer (to bring), poner (to put), de primero (as a starter), de segundo (as a main course), de postre (for dessert), la cuenta (bill), por favor (please)
- **Main gaps:** 12 in 3 exercises; 1 typed, 11 picked; 8 different answers; average guess chance 19%
  - Gap fill: `p167-19` (7), `p77-2` (1)
  - Multiple choice: `p168-test` (4)

#### Los pronombres de objeto directo (OD)

Direct object pronouns (lo, la, los, las) · `pronombres-od` · `direct-object-pronouns`

- **About:** grammar, tracked, lesson 6.3, p. 74, 112; 2 rules, 4 examples
- **Main gaps:** 18 in 4 exercises; 10 typed, 8 picked; 10 different answers; average guess chance 15%
  - Gap fill: `p74-1c` (3), `p167-21` (7)
  - Multiple choice: `p167-20` (6), `p168-test` (2)

#### Los pronombres de objeto indirecto (OI)

Indirect object pronouns · `pronombres-oi` · `indirect-object-pronouns`

- **About:** grammar, content only, lesson 6.3, p. 112; 2 rules, 2 examples
- **Main gaps:** none

#### Dígrafos

The letter pairs ch and ll · `digrafos-ch-ll` · `letter-pairs-ch-ll`

- **About:** pronunciation, content only, lesson 6.3, p. 75, 110; 2 rules, 4 examples
- **Main gaps:** 12 in 1 exercise; 0 typed, 12 picked; 2 different answers; average guess chance 50%
  - Gap fill: `p75-5a` (12)

### Unit 7 – Diversión

#### Proponer, invitar, aceptar y rechazar

Suggesting, inviting, accepting and refusing · `proponer-invitar` · `suggesting-and-inviting`

- **About:** communication, content only, lesson 7.1, p. 80, 82, 115; 8 rules, 24 examples
- **Words:** quedar (to meet up, to arrange to meet), invitar (to invite), aceptar (to accept), rechazar (to turn down, to refuse), pasear (to go for a walk), apetecer (to feel like, to fancy), vale (OK), de acuerdo (agreed, all right), estupendo/-a (great, wonderful), lo siento (I'm sorry)
- **Main gaps:** 20 in 4 exercises; 0 typed, 20 picked; 12 different answers; average guess chance 29%
  - Gap fill: `p171-2` (3)
  - Multiple choice: `p176-test` (3)
  - Classify: `p82-2b` (4), `p173-12` (10)

#### Ir + a + infinitivo

Going to: plans · `ir-a-infinitivo` · `going-to-future`

- **About:** grammar, tracked, lesson 7.1, p. 81, 115; 1 rule, 1 example
- **Words:** ir (to go)
- **Main gaps:** 4 in 1 exercise; 4 typed, 0 picked; 4 different answers; average guess chance 0%
  - Gap fill: `p172-6` (4)

#### Expresar deseo o intención

Wanting, preferring, feeling like · `deseo-intencion` · `wanting-and-preferring`

- **About:** grammar, tracked, lesson 7.1, p. 81, 115; 1 rule, 3 examples
- **Words:** querer (to want), preferir (to prefer), tener ganas de (to be in the mood for)
- **Main gaps:** 2 in 1 exercise; 0 typed, 2 picked; 2 different answers; average guess chance 33%
  - Multiple choice: `p176-test` (2)

#### Marcadores temporales del futuro

Future time expressions · `marcadores-futuro` · `future-time-expressions`

- **About:** grammar, tracked, lesson 7.1, p. 81; 1 rule, 3 examples
- **Words:** mañana (tomorrow), pasado mañana (the day after tomorrow), próximo/-a (next (before the noun)), que viene (next (after the noun))
- **Main gaps:** 1 in 1 exercise; 0 typed, 1 picked; 1 different answer; average guess chance 33%
  - Multiple choice: `p176-test` (1)

#### Expresar una condición: si

If + present · `condicion-si` · `if-plus-present`

- **About:** grammar, tracked, lesson 7.2, p. 82, 115; 1 rule, 3 examples
- **Words:** si (if), llamar (to call, to phone), necesitar (to need), contestar (to answer)
- **Main gaps:** 9 in 2 exercises; 3 typed, 6 picked; 9 different answers; average guess chance 11%
  - Gap fill: `p93-2e` (3)
  - Matching: `p172-9` (6)
- **Revisited in:** 8.2

#### Expresar opinión y acuerdo

Giving opinions, agreeing and disagreeing · `opinion-acuerdo` · `opinions-and-agreement`

- **About:** communication, content only, lesson 7.3, p. 84; 4 rules, 12 examples
- **Words:** creer (to think, to believe), pensar (to think), parecer (to seem), tener razón (to be right), estar de acuerdo (to agree), es verdad (it's true), en parte (partly)
- **Main gaps:** 14 in 3 exercises; 0 typed, 14 picked; 8 different answers; average guess chance 29%
  - Multiple choice: `p176-test` (1)
  - Classify: `p84-1b` (8), `p175-23` (5)

#### C / Z

Spelling and sound of c and z · `c-z` · `c-and-z`

- **About:** pronunciation, tracked, lesson 7.3, p. 84, 110; 4 rules, 11 examples
- **Main gaps:** 12 in 1 exercise; 0 typed, 12 picked; 2 different answers; average guess chance 50%
  - Gap fill: `p174-18` (12)

### Unit 8 – Clima

#### Hablar del tiempo

Talking about the weather · `hablar-del-tiempo` · `talking-about-the-weather`

- **About:** grammar, tracked, lesson 8.1, p. 90, 114; 7 rules, 14 examples
- **Words:** el tiempo (weather; time), el grado (degree)
- **Main gaps:** 5 in 2 exercises; 1 typed, 4 picked; 5 different answers; average guess chance 27%
  - Multiple choice: `p184-test` (4)
  - Short answer: `p183-17` (1)
- **Together with:** `estar` (1)

#### Conectores: además, aunque

Besides and although · `conectores-ademas-aunque` · `connectors-besides-although`

- **About:** grammar, tracked, lesson 8.1, p. 91, 115; 2 rules, 3 examples
- **Words:** además (besides, in addition), aunque (although)
- **Main gaps:** 9 in 5 exercises; 0 typed, 9 picked; 2 different answers; average guess chance 25%
  - Gap fill: `p91-2a` (2), `p179-3` (2), `p180-4` (2), `p185-d1-3` (1)
  - Multiple choice: `p184-test` (2)
- **Helps in:** 1 gap: `p180-4` (1)
- **Together with:** `conectores-y-tambien-o-pero` (1)

#### Hacer comparaciones

Comparing: more than, less than · `comparativos` · `comparatives`

- **About:** grammar, tracked, lesson 8.3, p. 52, 94, 116; 7 rules, 10 examples
- **Words:** más (more, most), menos (less, least), bueno/-a (good), mejor (better, best), malo/-a (bad), peor (worse, worst), tarde (late), temprano (early)
- **Main gaps:** 8 in 2 exercises; 5 typed, 3 picked; 8 different answers; average guess chance 12%
  - Multiple choice: `p184-test` (3)
  - Short answer: `p148-6` (5)

#### Indicar igualdad

Comparing: as… as, the same · `igualdad` · `comparing-equals`

- **About:** grammar, tracked, lesson 8.3, p. 94, 116; 3 rules, 4 examples
- **Words:** tan (so, as (before an adjective)), tanto/-a (as much, as many), como (as, like), mismo/-a (same)
- **Main gaps:** 3 in 2 exercises; 0 typed, 3 picked; 3 different answers; average guess chance 26%
  - Gap fill: `p185-d1-3` (1)
  - Multiple choice: `p184-test` (2)

#### LL / Y

Sound of ll and y · `ll-y` · `ll-and-y`

- **About:** pronunciation, content only, lesson 8.3, p. 95, 110; 2 rules, 0 examples
- **Main gaps:** none

#### El voseo

Vos instead of tú (Argentina and other countries) · `voseo` · `vos-instead-of-tu`

- **About:** grammar, content only, lesson 8.3, p. 95, 113; 1 rule, 5 examples
- **Main gaps:** 10 in 4 exercises; 3 typed, 7 picked; 3 different answers; average guess chance 33%
  - Gap fill: `p95-5` (2), `p183-12` (6)
  - Multiple choice: `p184-test` (1)
  - Short answer: `p183-17` (1)

### Unit 9 – Viajes

#### Saber y conocer

To know: saber and conocer · `saber-conocer` · `saber-vs-conocer`

- **About:** grammar, tracked, lesson 9.1, p. 101; 2 rules, 6 examples
- **Words:** saber (to know (facts, how to do something)), conocer (to know (people, places), to meet), cantar (to sing), cocinar (to cook), tocar (to play (an instrument); to touch), enseñar (to teach, to show), patinar (to skate)
- **Main gaps:** 31 in 4 exercises; 28 typed, 3 picked; 16 different answers; average guess chance 3%
  - Gap fill: `p101-4` (9), `p188-6` (12)
  - Multiple choice: `p192-test` (3)
  - Short answer: `p188-5` (7)
- **Helps in:** 1 gap: `p192-test` (1)
- **Together with:** `presente-yo-irregular` (11), `poder-infinitivo` (1)

#### La doble negación: no… ni…

Neither… nor · `doble-negacion` · `neither-nor`

- **About:** grammar, tracked, lesson 9.1, p. 101; 1 rule, 1 example
- **Words:** ni (neither, nor)
- **Main gaps:** 7 in 1 exercise; 7 typed, 0 picked; 7 different answers; average guess chance 0%
  - Transform: `p188-7` (7)

#### Preguntar y dar direcciones

Asking for and giving directions · `dar-direcciones` · `asking-for-and-giving-directions`

- **About:** communication, content only, lesson 9.2, p. 102, 116; 4 rules, 9 examples
- **Words:** todo recto (straight on), al final de (at the end of), al lado (right beside, next door), aquí (here), la calle (street), perdone / perdona (excuse me), disculpe / disculpa (excuse me)
- **Main gaps:** none

#### Números ordinales

Ordinal numbers: first, second… · `numeros-ordinales` · `ordinal-numbers`

- **About:** vocabulary, tracked, lesson 9.2, p. 102, 103; 3 rules, 15 examples
- **Main gaps:** 14 in 3 exercises; 7 typed, 7 picked; 12 different answers; average guess chance 24%
  - Gap fill: `p190-14` (7)
  - Multiple choice: `p190-15` (6), `p192-test` (1)

#### Abreviaturas en las direcciones

Abbreviations in addresses · `abreviaturas` · `address-abbreviations`

- **About:** pronunciation, content only, lesson 9.2, p. 103; 2 rules, 13 examples
- **Main gaps:** 19 in 3 exercises; 13 typed, 6 picked; 15 different answers; average guess chance 5%
  - Gap fill: `p190-17` (6)
  - Transform: `p103-3b` (3)
  - Short answer: `p190-16` (10)

#### Por y para

Por and para · `por-para` · `por-vs-para`

- **About:** grammar, tracked, lesson 9.2, p. 103, 115, 116; 4 rules, 9 examples
- **Words:** por (because of; along, through), para (for; in order to)
- **Main gaps:** 1 in 1 exercise; 0 typed, 1 picked; 1 different answer; average guess chance 33%
  - Multiple choice: `p192-test` (1)

#### El pretérito perfecto

Present perfect · `preterito-perfecto` · `present-perfect`

- **About:** grammar, tracked, lesson 9.3, p. 104, 105, 115; 10 rules, 15 examples
- **Words:** haber (to have (helper verb: to have done)), hoy (today), esta mañana (this morning), alguna vez (ever, at some time), muchas veces (many times), varias veces (several times), nunca (never)
- **Main gaps:** 23 in 4 exercises; 19 typed, 4 picked; 20 different answers; average guess chance 6%
  - Gap fill: `p190-20` (6), `p191-23` (6)
  - Multiple choice: `p192-test` (4)
  - Transform: `p190-21` (7)

#### Participios irregulares

Irregular participles · `participios-irregulares` · `irregular-participles`

- **About:** grammar, tracked, lesson 9.3, p. 104, 115; 1 rule, 10 examples
- **Words:** hacer (to do, to make), decir (to say, to tell), abrir (to open), romper (to break), ver (to see, to watch), escribir (to write), poner (to put), morir (to die), volver (to return, to go back), descubrir (to discover)
- **Main gaps:** 14 in 3 exercises; 13 typed, 1 picked; 12 different answers; average guess chance 2%
  - Gap fill: `p191-23` (4)
  - Multiple choice: `p192-test` (1)
  - Transform: `p190-21` (9)
