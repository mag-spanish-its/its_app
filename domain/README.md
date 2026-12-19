# Domain model

**Source of truth for the domain model**: what it contains, how data gets in, and the rules for both.
When a decision changes, change this file in the same PR and add a line to §6.

`v0.4 · 18 Dec 2026 · test run on Diverso 1`

The first version (two layers, Relations, PCIC linking, per-record provenance) was dropped as too complex for a first
run; it is in the git history (`9937e8b`).

---

## 1. Purpose

The domain model is the verified source of **what is taught**: grammar and communication concepts with their rules
and examples, vocabulary, and exercises, in the order a learner meets them. Every other part of the ITS reads from it.

**Traceability:** every concept, word group and exercise carries the book page it comes from, so an exercise, grade or
explanation can be traced back to the book.

## 2. Principles

1. **Simple first.** One file per book, nested in learning order. The only links are from a gap to the concepts it
   needs and from an exercise to its word groups.
2. **Learning order = file order.** Units and lessons appear as in the book; each lesson holds its own concepts,
   vocabulary and exercises.
3. **Two files per book.** The *extraction* (`diverso1.json`) copies the book and is not edited any more. The *enhanced*
   file (`diverso1-enhanced.json`) is what the app uses: concepts sized for mastery tracking, exercises that work
   without pictures or audio, every text in Spanish and English. `diverso1-changes.md` says what changed and why;
   `diverso1-stats.md` is generated and shows how much practice each concept has.
4. **Verbatim extraction.** In the extraction all Spanish is copied as printed; only the English glosses (`words[].en`)
   and the exercise `answers` are ours. The enhanced file keeps the book's explanations and examples in `rules`; rules
   we regrouped or corrected carry `"edited": true`.
5. **Files in git are the source of truth**; a database comes later as a build output.

## 3. File format

### 3.1 Extraction

Schema: [`schemas/textbook.schema.json`](../schemas/textbook.schema.json). Check a file with
`python scripts/check_textbook.py domain/staging/diverso1.json`.

```
book {title, publisher, pdf_page_offset}
units[] {number, title, goals {grammar, vocabulary, pronunciation, communication}, lessons[]}
  lessons[] {title, concepts[], vocabulary[], exercises[], skipped[]}
    concepts[]   {id, title, kind, pages, rules[] {text?, examples?}}
    vocabulary[] {topic, page, words[] {es, en}}
    exercises[]  {page, number, instruction, type, concepts[], word_bank?, example?, transformed?, items[]}
      items[]    {text, options?, answers[][]}
```

- **Pages** are printed book pages; `pdf_page = book_page + pdf_page_offset`.
- **Concept** = one box of the book (GRAMÁTICA, COMUNICACIÓN, ORTOGRAFÍA Y PRONUNCIACIÓN, or the rule part of LÉXICO)
  plus the lines the Gramática appendix adds on the same topic. `kind`: `grammar`, `communication`, `pronunciation`,
  `vocabulary`. `id` is a Spanish slug without accents, unique in the file.
- **Tables** are not stored as tables: each row becomes a rule with examples (conjugations as `(yo) soy`,
  transformations as `la puerta → las puertas`).
- **Vocabulary** groups come from the Léxico appendix (or a LÉXICO box), placed in the lesson that teaches them.
- **Exercise types:** `gap_fill`, `multiple_choice`, `matching`, `transform`, `word_order`, `classify`,
  `short_answer`. Gaps are written `___`; `answers` holds one list per gap with every accepted answer
  (multiple choice: one list with the correct option).

### 3.2 Enhanced file

Schema: [`schemas/textbook-enhanced.schema.json`](../schemas/textbook-enhanced.schema.json). Check it with
`python scripts/check_textbook.py domain/staging/diverso1-enhanced.json`, and after every edit regenerate the statistics
with `python scripts/concept_stats.py domain/staging/diverso1-enhanced.json`. Fields marked `*` have an English version
next to them (`title` and `title_en`):

```
units[]        {number, title*, goals*, lessons[]}
  lessons[]    {title*, concepts[], revisits[], vocabulary[], exercises[], skipped[]}
    concepts[]   {id*, title*, kind, tracked, explanation*, pages, rules[], words[]?}
    vocabulary[] {id*, topic*, page, words[], rules[]?}
      words[]    {id, es, en}
      rules[]    {text*?, examples*?, edited?}
    exercises[]  {id, page, number, instruction*, type, vocabulary[]?, word_bank?, example*?, transformed?, items[]}
      items[]    {id, text*, options?, answers[][], targets[][]}
```

- **Two languages.** The Spanish field has no suffix, the English one ends in `_en`; lists have the same length and order.
  `options`, `answers` and `word_bank` are not translated, because they are the language being practised. An item's
  `text_en` has the first accepted answer filled in, so show it only after the learner has answered.
- **`rules` and `explanation`.** `rules` is the book's own text. `explanation` is a short version for the learner, written by
  Claude in both languages.
- **Words** are in word groups and in concepts. A concept's `words` are the ones it is about, in dictionary form: `ir` in
  `presente-ir`, `ella` in `pronombres-sujeto`. Knowing a word and using it right are two things: the word *ir* = "to go" is
  one vocabulary card, the forms *voy, vas, va* are the concept. Conjugated forms, articles and pronouns such as *me* and
  *lo* are not words here, because they mean little without the grammar.
- **One word, one card.** The same word has the same `id`, `es` and `en` wherever it appears and is learned once. Words with
  exactly the same `en` are synonyms (*empezar*, *comenzar*): either one is a right answer. Other lookalikes have a hint
  in brackets (*ser*, *estar*).
- **One entry, one word.** A country and its nationality are two words (*Alemania*, *alemán/-ana*), although the book prints them
  together. Gender and number forms are one word.
- **Evidence for words.** A grammar gap counts for its concepts only, also when the answer is a form of the word. A word is
  reviewed with its own card, and joins the learner's cards when the lesson that first lists it is taught.
- **`revisits`** = ids of older concepts that come back in this lesson. An exercise's `vocabulary` = ids of the word groups it
  practises.
- **Concept size.** One thing a learner can know or not know. Split when someone could know one half without the other;
  merge when the same knowledge is behind both. A rule taught much later stays separate, so it is not hidden inside a
  concept that is already mastered. Word lists are vocabulary, not concepts.
- **`tracked`** = the learner model keeps a BKT estimate for it. The rest is content only.
- **`targets`** holds one list of concept ids per gap. The **first is the main concept**: a right answer is evidence for
  it, a wrong one against it unless the error clearly points to another concept in the list. An empty list means the gap
  practises only vocabulary.
- **Order.** An exercise only targets concepts taught in the same or an earlier lesson; a few exercises were moved for
  this. `page` and `number` still say where they are printed.
- **IDs are frozen** once learner data exists: concepts (`ser-estar`), exercises (`p147-3`), items (`p147-3-1`), word
  groups (`voc-colores`), words (`mesa`). New items get new ids; never renumber. `id_en` is for reading only; nothing refers to it.
- **Guess rates** for BKT are not stored: they follow from `type`, `options` and `word_bank`.

## 4. Extraction rules

- **Lessons:** the student-book lesson and the workbook pages with the same title are one lesson; the unit's
  Autoevaluación is its last lesson. Country pages become a lesson only when they have a usable exercise.
- **Keep** an exercise when its printed items can be checked without audio, pictures or personal information, even if
  the instruction says *Escucha*. When unsure, keep it.
- **Transform** formats we cannot use (mind maps, tables, crosswords, ordering, connecting columns) into one of our
  types and say how in `transformed`. When a picture holds needed information, its content goes into the instruction
  in `[brackets]` or into the item as a hint.
- **Skip** (listed in `skipped` with page, number and reason): audio-only, picture-only, speaking and pair work, open
  writing, personal questions, opinion, general or cultural knowledge, and questions about the learner's own language.
- Handwritten answers in the scan are ignored.

## 5. Source: Diverso 1

| | |
|---|---|
| Book | *Diverso 1*, SGEL — student book (units 0–9), Gramática and Léxico appendices, Cuaderno de ejercicios, transcripts |
| File | `raw/Diverso1.pdf` — 204 pages, image scan without a text layer; `pdf_page = book_page + 2` |
| Structure | Unit opener, three lessons, a country spread and *Acción – Reflexión* per unit (pp. 19–109); Gramática pp. 110–116 by topic; Léxico pp. 117–120 by unit; workbook pp. 123–194 (8 pages per unit, ending with an Autoevaluación) |
| Answer key | **None** (pp. 195–200 are audio transcripts). All answers are written by Claude and need review |
| Files | Units 1–9: `domain/staging/diverso1.json` (extraction), `diverso1-enhanced.json` (in use), `diverso1-changes.md` (what changed), `diverso1-stats.md` (generated). Unit 0 (*¡Hola!*) is skipped by decision; its greetings and the numbers 0–19 are in the enhanced file because later exercises need them |
| Licence | Commercial. Stored for this **test run only**; neither file must be shown to learners or published until this is decided. Most Spanish text in the enhanced file is still the book's |

## 6. Decisions

| ID | Decision |
|---|---|
| D201 | First run is simple: one file per book, nested book → units → lessons (15 Dec 2026) |
| D202 | Diverso 1 is the test book; unit 0 is skipped |
| D203 | Spanish is extracted verbatim; only English glosses and answers are ours. The verbatim restriction for commercial books is lifted for the test run |
| D204 | Tables are parsed into rules and examples, never stored as tables |
| D205 | Exercises are kept when checkable, transformed when the format is unusable, skipped (with a reason) otherwise |
| D206 | No per-record provenance or status; review and approval happen in git. (Its "no IDs beyond concept ids" is replaced by D210) |
| D207 | The extraction stays untouched; improvements go into a separate enhanced file with a change log (18 Dec 2026) |
| D208 | 80 concepts, 64 tracked by BKT. Word lists are vocabulary, not concepts |
| D209 | Evidence is per gap: `targets` with the main concept first. An exercise may involve any number of concepts |
| D210 | Exercises, items and word groups have frozen ids, because learner answers refer to them. Ids are plain slugs |
| D211 | Every exercise must be solvable from its own text: no pictures, recordings or other pages |
| D212 | Concepts have a short explanation written by Claude; the book's Spanish rules stay next to it |
| D213 | Every Spanish text in the enhanced file has an English version in a field with the suffix `_en`. Answers, options and word banks are not translated (18 Dec 2026) |
| D214 | Statistics are generated from the enhanced file by a script and never edited by hand |
| D215 | Words from grammar (*ella*, *ir*, *dónde*) are vocabulary too: each concept lists the words it is about. Meaning is tracked per word, use per concept, and an answer updates only one of them |
| D216 | Every word has a frozen id and is one card, however many places list it |
| D217 | Countries and nationalities are separate words: one is a noun, the other an adjective |

## 7. Open questions

- Licensing of Diverso 1 text beyond the test run (keep, rewrite, or replace with an open book).
- 10 tracked concepts have fewer than 5 gaps, e.g. `ser-estar`, `por-para`, and 34 are never the main concept again after
  the unit that teaches them (`diverso1-stats.md`, section 2). They need generated exercises before BKT can say much
  about them.
- Nouns and other words that only occur in exercise and example texts are in no list yet.
- Levels (CEFR) per concept: not extracted; the book's level and PCIC linking come later.
