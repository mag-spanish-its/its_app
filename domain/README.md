# Domain model

**Source of truth for the domain model**: what it contains, how data gets in, and the rules for both.
It replaces the Notion pages *Domain model and knowledge ingestion* (unit 01) and *Domain import plan* for everything
implementation-related. When a decision changes, change this file in the same PR and add a line to §16.

`v0.1 · 3 Dec 2026 · issue #5`

---

## 1. Purpose

The domain model is the single verified source of **what is taught**: grammar concepts with explanations, forms, rules,
exceptions, examples and typical errors; vocabulary; exercises from the sources; the order in which things are
introduced; dependencies between concepts; and a CEFR level (A1, A2, B1) for everything.

Every other part of the ITS reads from it (exercise generation, answer checking, explanations, the pedagogical model,
later the chat). LLMs help **build** it offline; they never change it at runtime.

**Traceability is the core idea.** Every record says where it came from (source, page, extraction) and whether a
human approved it, so every exercise, grade and explanation can be traced back to concepts, rules and sources.

## 2. Principles

1. **Two layers.** A *canonical* layer (book-independent: topics, concepts, rules, words) and a *source* layer (what one
   source contains and in which order). Sources map onto canonical entities, so adding a second book is a merge,
   not a rewrite.
2. **Files are the source of truth; the database is a build output.** Curated JSON lives in git, is validated, then
   loaded into the database. Git gives review, history and versions.
3. **One source at a time.** Each source is extracted on its own into its own files. Joining sources (PCIC ↔ book,
   book ↔ book) is a separate, reviewed step.
4. **Provenance and review on everything.** Each record says where it came from and has a `status`; only `approved`
   records reach the app.
5. **Levels come from the curriculum (PCIC), not from the book.** The book gives the order; PCIC gives the level.
6. **Our own words.** Explanations and rules are concise rewrites in English, also for open-licence books
   (consistency). Commercial-book text is never stored (§13).
7. **Mark what Claude invented.** Anything not stated in the source (alternative translations, common errors,
   exercise answers when there is no key) is marked `origin: generated` and reviewed like everything else.

## 3. Granularity

Three levels:

| Level | Example | Used for |
|---|---|---|
| Area | Verbs; Pronouns; Sentence structure | Navigation (`Topic.area`) |
| Topic | Present indicative; *ser* vs *estar* | Grouping, progress overview |
| **Concept** (atomic) | Present of regular -ar verbs; *estar* for location | Mastery tracking, exercise targeting, prerequisites |

A concept is atomic when it is (1) taught as a unit, (2) has its own statement of form or use, (3) an error can be
attributed to it from a single answer, and (4) a learner meets it often enough to track it. This is the *knowledge
component* of the KLI framework [R1].

**Do not split by person or number.** Person, number, tense and mood are stored as `features` on exercise items, so
"1st person plural" errors can still be analysed without fragmenting mastery.

**Concept kinds** (`Concept.kind`):

| Kind | Meaning | Example |
|---|---|---|
| `form` | How something is built | Endings of regular -ar verbs; irregular stems |
| `use` | When or why it is used | *estar* for feelings |
| `contrast` | Choosing between two options; gets its own concept because the choice is the real difficulty | *ser* vs *estar*; *por* vs *para* |
| `structure` | Word order and constructions | *gustar* construction; clitic position |
| `lexical_grammar` | Fixed patterns | *tener que* + infinitive; *ir a* + infinitive |

Granularity will be revisited after the pilot slice (§9).

## 4. Data model

One JSON Schema file per entity in `schemas/` (draft 2020-12). Shared parts live in `schemas/common.schema.json`.
Field tables below are the contract; the schemas implement them.

### 4.1 Fields on every record

| Field | Type | Req. | Notes |
|---|---|---|---|
| `id` | string | yes | Stable ID, see §5 |
| `status` | `draft` \| `approved` \| `rejected` | yes | Claude output is always `draft`. Only Maks sets `approved`/`rejected`. Rejected records stay in the file (evaluation), they are never merged |
| `provenance` | array of Provenance | yes | At least one entry; a merged record keeps one entry per source |
| `review` | `{reviewer, date, notes}` | no | Filled when the status changes |

**Content entities** (Concept, Rule, CommonError, Example, Lexeme, SourceExercise) also carry:

| Field | Type | Req. | Notes |
|---|---|---|---|
| `level` | `{cefr, basis, ref}` | staging: no · canonical: yes | `cefr`: `A1` \| `A2` \| `B1`. `basis`: `pcic` \| `ucni_nacrt` \| `elelex` \| `book` \| `editorial`. `ref`: e.g. the PCIC item ID. Claude may propose a level with `basis: editorial`; PCIC linking replaces it |
| `variety` | `general` \| `es-ES` \| `es-419` | yes | `general` when nothing is region-specific (§6) |

**Provenance** (one entry):

| Field | Type | Req. | Notes |
|---|---|---|---|
| `source_id` | `src.*` | yes | |
| `origin` | `extracted` \| `generated` \| `imported` \| `manual` | yes | `extracted`: stated in the source. `generated`: proposed by Claude, not in the source. `imported`: script from a structured dataset. `manual`: added by Maks |
| `locator` | `{pages, section, exercise, item}` | for extracted | `pages`: `[start, end]` **printed book pages**. `section`: e.g. `"Lengua 1.2"`. `exercise`/`item`: numbers as printed |
| `extraction_id` | `run.*` | when from Claude | Points to the ExtractionRun (§4.6) |
| `evidence` | string | no | Short verbatim quote (≤ 25 words) from the cited page, so a check can confirm the item is really there [R6]. Staging only; dropped when merged |
| `licence` | SPDX string | no | Only when it differs from the source's licence (e.g. third-party OER inside the book) |

### 4.2 Canonical layer

**Topic**

| Field | Type | Req. | Notes |
|---|---|---|---|
| `area` | string | yes | e.g. `verbs`, `pronouns`, `nouns_articles`, `adjectives`, `sentence_structure`, `numbers_time`, `sounds_spelling` |
| `title` | string | yes | English |

**Concept**

| Field | Type | Req. | Notes |
|---|---|---|---|
| `topic_id` | `topic.*` | yes | |
| `title` | string | yes | English, e.g. "Present tense of *ser*" |
| `kind` | enum (§3) | yes | |
| `summary` | string | yes | One line |
| `explanation` | markdown | yes | Learner-facing, English, our words, short |
| `forms` | array of `{label, lexeme_id, features, cells}` | no | Paradigm tables. `cells` keys: `1sg`, `2sg`, `2sg_vos`, `3sg`, `1pl`, `2pl`, `3pl` (`2pl` = *vosotros*, `3pl` covers *ustedes*) |
| + `level`, `variety` | | | §4.1 |

Rules, errors and examples point **to** their concept (one direction only, so there is nothing to keep in sync).
Links between concepts, to PCIC items and to functions are **Relation** records.

**Rule**

| Field | Type | Req. | Notes |
|---|---|---|---|
| `concept_id` | `concept.*` | yes | |
| `kind` | `rule` \| `exception` \| `note` | yes | |
| `statement` | string | yes | One or two sentences, English, our words |
| `conditions` | string | no | When it applies |
| `example_ids` | array of `example.*` | no | |

**CommonError**

| Field | Type | Req. | Notes |
|---|---|---|---|
| `concept_id` | `concept.*` | yes | |
| `wrong` | string | yes | e.g. `*Yo es estudiante` |
| `right` | string | yes | e.g. `Yo soy estudiante` |
| `explanation` | string | yes | Why it is wrong, English |
| `example_ids` | array | no | |

Books rarely list errors; most CommonErrors are `origin: generated`. PCIC asterisked examples give `extracted` ones.

**Example**

| Field | Type | Req. | Notes |
|---|---|---|---|
| `es` | string | yes | Correct accents and ¿ ¡ |
| `en` | string | yes | Main translation |
| `alt_translations` | array of string | no | Other acceptable English translations (usually `generated`) |
| `concept_ids` | array of `concept.*` | yes | At least one |
| `lexeme_ids` | array of `lex.*` | no | Filled later (lemmatiser) |
| `is_correct` | boolean | yes | `false` = illustrates an error |
| `error_id` | `err.*` | when `is_correct` is false | |

**Lexeme**

| Field | Type | Req. | Notes |
|---|---|---|---|
| `lemma` | string | yes | Dictionary form: infinitive, masculine singular |
| `pos` | UD tag | yes | `NOUN` `VERB` `ADJ` `ADV` `PRON` `DET` `ADP` `CCONJ` `SCONJ` `NUM` `INTJ` `PROPN` |
| `gender` | `m` \| `f` \| `mf` | nouns | |
| `is_phrase` | boolean | no | Multi-word expressions (*hace calor*); `pos` is the head's POS |
| `verb_classes` | array | no | e.g. `e_ie`, `o_ue`, `e_i`, `c_zc`, `irregular_yo`, `irregular`; filled by the kaikki.org import |
| `senses` | array of `{id, gloss_en, gloss_sl, accepted_translations}` | yes | At least one; `gloss_sl` later |
| `themes` | array of string | no | e.g. `classroom`, `family` |

**Relation** (edges between records; one table, names follow the L2 Network [R2])

| Field | Type | Req. | Notes |
|---|---|---|---|
| `type` | enum | yes | `requires` (hard prerequisite, no cycles) · `builds_on`, `contrasts_with` (soft, for revision and distractors) · `variant_of` · `realizes` (concept → function) · `curriculum_ref` (concept → PCIC item) |
| `subject_id` | ID | yes | |
| `object_id` | ID | yes | |
| `match` | `exact` \| `broad` \| `narrow` \| `related` | `curriculum_ref` | How well the concept matches the PCIC item |
| `justification` | `manual` \| `lexical` \| `llm` | yes | How the link was found, after SSSOM [R3] |
| `confidence` | number 0–1 | no | For `llm` / `lexical` proposals |

`precedes` is never stored: it is derived from the course sequence (Introductions).

**Function** (communicative function from PCIC *Funciones*; optional layer)

| Field | Type | Req. | Notes |
|---|---|---|---|
| `pcic_code` | string | yes | e.g. `funciones.3.2` |
| `title_en` | string | yes | Our paraphrase |

### 4.3 Curriculum: PcicItem

Parsed by script from saved PCIC HTML (§10).

| Field | Type | Req. | Notes |
|---|---|---|---|
| `pcic_code` | string | yes | e.g. `gramatica.9.1.1` |
| `component` | `gramatica` \| `funciones` \| `nociones_especificas` \| `ortografia` | yes | |
| `path` | array of string | yes | Headings, e.g. `["El verbo", "Indicativo", "Presente"]` |
| `level` | `A1` \| `A2` \| `B1` \| `B2` | yes | The PCIC column |
| `facet` | `forma` \| `valores` \| `distribucion` \| `other` | no | PCIC subsection |
| `statement_en` | string | yes | Our English paraphrase (Claude, spot-checked) |
| `examples` / `wrong_examples` | array of string | no | Asterisked examples go to `wrong_examples`; see §13 for storage |
| `variety` | enum | yes | From bracketed notes (*[Hispanoamérica]*) |
| `cross_refs` | array of string | no | e.g. `funciones.3.2` |

### 4.4 Morphology: VerbForm

Imported by script from UniMorph, cross-checked against the Jehle database (issue #2). Never extracted by Claude.

| Field | Type | Req. | Notes |
|---|---|---|---|
| `lexeme_id` | `lex.*` | yes | |
| `form` | string | yes | |
| `features` | string | yes | UniMorph tags, e.g. `V;IND;PRS;1;SG` |
| `variety` | enum | yes | |
| `sources` | array | yes | e.g. `["unimorph", "jehle"]` |
| `verified` | boolean | yes | `true` when UniMorph and Jehle agree |

### 4.5 Source layer

**Source**

| Field | Type | Req. | Notes |
|---|---|---|---|
| `title`, `authors`, `year`, `publisher`, `url` | | yes | `doi` optional |
| `licence` | SPDX | yes | e.g. `CC-BY-NC-4.0` |
| `variety` | enum | yes | The source's main variety |
| `level_claimed` | string | no | e.g. "first-year college (≈ A1–A2)" |
| `file` | string | no | File name in `raw/` |
| `page_offset` | integer | for PDFs | `pdf_page = book_page + page_offset` |
| `permission_note` | string | no | |

**SourceUnit** (chapter, module, grammar section, vocabulary list, review)

| Field | Type | Req. | Notes |
|---|---|---|---|
| `source_id` | `src.*` | yes | |
| `parent_id` | unit ID | no | Module → chapter, Lengua → module |
| `type` | `chapter` \| `module` \| `lengua` \| `vocabulary` \| `review` \| `appendix` | yes | `lengua` = a grammar section |
| `number` | string | no | As printed, e.g. `"1.2"` |
| `title` | string | yes | As printed |
| `pages` | `[start, end]` | yes | Printed book pages |
| `order` | integer | yes | Position within the parent |
| `objectives` | array of string | no | The book's "I can …" statements for this unit |

**Introduction** (how the course order is kept)

| Field | Type | Req. | Notes |
|---|---|---|---|
| `unit_id` | unit ID | yes | Where the item first appears |
| `position` | integer | yes | Order within the unit |
| `item_type` | `concept` \| `lexeme` | yes | |
| `item_id` | ID | yes | |
| `role` | `introduces` \| `reviews` \| `extends` | yes | |

The app follows one active course sequence (book 1's introduction order); `requires` constrains it.

**SourceExercise**

| Field | Type | Req. | Notes |
|---|---|---|---|
| `unit_id` | unit ID | yes | |
| `number` | integer | yes | As printed |
| `title` | string | no | As printed |
| `type` | enum | yes | `gap_fill` · `multiple_choice` · `matching` · `translation_es_en` · `translation_en_es` · `vocabulary` · `comprehension` · `open` · `other` |
| `instruction` | string | yes | Short; English |
| `word_bank` | array of string | no | |
| `items` | array of ExerciseItem | auto-checkable types | Empty for `comprehension`, `open`, `other` |
| `concept_ids` | array of `concept.*` | yes | May be empty for purely communicative exercises |
| `template_ok` | boolean | yes | Usable as a pattern for generating new items |
| + `level`, `variety` | | | §4.1 |

**ExerciseItem**: `{n, prompt, gaps, answers, answer_origin, features, concept_ids, lexeme_ids}`.
`prompt` marks gaps as `{1}`, `{2}`, …; each gap in `gaps` is `{n, answers, hint}` where `answers` lists **every**
acceptable answer and `hint` is e.g. the infinitive in parentheses. Translation and multiple-choice items use
`answers` (and `options`) directly. `answer_origin`: `key` (from an answer key) or `generated`. `features`: any of
`person`, `number`, `tense`, `mood`, `gender`.

### 4.6 ExtractionRun

One per Claude extraction. Stored as the `extraction` block at the top of every staging file.

| Field | Type | Req. | Notes |
|---|---|---|---|
| `id` | `run.*` | yes | |
| `source_id` | `src.*` | yes | |
| `slice` | string | yes | e.g. `ch01-a` |
| `pages` | `{book: [s, e], pdf: [s, e]}` | yes | |
| `prompt` | string | yes | Path and version, e.g. `prompts/extract_textbook.md@v1` |
| `schema_version` | string | yes | Version of the schema set (§12) |
| `model` | string | yes | As shown in the chat, e.g. `Claude Opus 5.5` |
| `interface` | `claude.ai` \| `claude_code` \| `api` | yes | |
| `date` | date | yes | |
| `operator` | string | yes | |
| `review_minutes` | integer | no | Filled after review; gives review time per page |
| `notes` | string | no | e.g. "output cut off, second pass for exercises" |

**Staging file** (one per slice) = `{"extraction": …, "units": [], "introductions": [], "topics": [], "concepts": [],
"rules": [], "common_errors": [], "examples": [], "lexemes": [], "exercises": [], "relations": []}`.
The schema for it is `schemas/textbook-extraction.schema.json`; PCIC has its own (`pcic-extraction`).

## 5. IDs

- Dot-separated, lowercase. Each segment uses `a–z`, `0–9`, `_`, `-` and the Spanish letters `á é í ó ú ü ñ`
  (so `lex.año.noun` and `lex.ano.noun` stay different).
- Stable: once a record is approved its ID never changes. If the meaning changes, create a new record and reject
  the old one.
- Claude reuses existing IDs from the registry (§8) and proposes new ones for new things; Maks fixes IDs at review.

| Entity | Pattern | Example |
|---|---|---|
| Source | `src.<source>` | `src.empecemos` |
| SourceUnit | `src.<source>.<unit path>` | `src.empecemos.ch01`, `src.empecemos.ch01.a`, `src.empecemos.ch01.l1_2`, `src.empecemos.ch01.review` |
| SourceExercise | `src.<source>.<chapter>.ex<nnn>` | `src.empecemos.ch01.ex015` |
| Introduction | `intro.<source>.<unit>.<nn>` | `intro.empecemos.l1_2.03` |
| Topic | `topic.<slug>` | `topic.ser_estar` |
| Concept | `concept.<topic slug>.<slug>` | `concept.ser_estar.ser_present` |
| Rule | `rule.<concept tail>.<nn>` | `rule.ser_estar.ser_present.01` |
| CommonError | `err.<concept tail>.<slug>` | `err.ser_estar.ser_present.yo_es` |
| Example | `example.<concept tail>.<nnn>` | `example.ser_estar.ser_present.004` |
| Lexeme | `lex.<lemma>.<pos>` (spaces → `_`) | `lex.estar.verb`, `lex.hace_calor.verb` |
| Sense | `<lexeme id>.s<n>` | `lex.banco.noun.s1` |
| VerbForm | `vf.<lemma>.<tags>` | `vf.ser.v_ind_prs_1_sg` |
| PcicItem | `pcic.<component>.<code>.<level>.<nn>` | `pcic.gramatica.9_1_1.a1.02` |
| Function | `fn.<code>` | `fn.3_2` |
| Relation | `rel.<type>.<subject tail>--<object tail>` | `rel.requires.ser_estar.ser_present--pronouns.subject` |
| ExtractionRun | `run.<source>.<slice>.<nn>` | `run.empecemos.ch01-a.01` |

"Tail" = the ID without its first segment.

## 6. Levels and variety

- **Level precedence:** PCIC > učni načrt > ELELex (words only) > book > editorial judgement. All bases can be stored;
  disagreements are logged, not silently resolved. The učni načrt has no grammar inventory, so it does not set
  concept levels; it gives context (variety policy, translation as mediation, content areas).
- **Variety:** `general` \| `es-ES` \| `es-419` on rules, examples, lexeme senses, verb forms and exercises. Each
  source is tagged with its main variety. The app's target variety is a setting (default `es-ES`, matching PCIC);
  answer checking accepts any standard variety and notes the difference.
- ¡Empecemos! teaches the Latin American system (*ustedes* for plural "you") and shows *vos* and *vosotros* as
  "alternative forms": tag those forms `es-419` (vos) and `es-ES` (vosotros), and the rest `general` where it is.

## 7. Files and folders

```
domain/
  README.md                 this file
  staging/<source>/         Claude's extraction output, one file per slice; you review and approve here
  pcic/                     parsed PCIC items (script output)
  sources/<source>/         approved source-layer records after merge (Source, SourceUnit, Introduction, SourceExercise)
  canonical/                approved canonical records after merge, one JSON array per entity type
                            (topics.json, concepts.json, rules.json, …); split by topic if a file gets too big
schemas/                    one JSON Schema per entity + common.schema.json + per-source extraction envelopes
schemas/examples/           one valid sample file per schema
prompts/                    versioned extraction prompts
scripts/                    slicing, check, merge, import scripts (Python)
raw/                        PDFs, saved HTML, slices (git-ignored)
```

Format: UTF-8 JSON, 2-space indent, records in book order. Do not reformat whole files (keeps diffs reviewable).

## 8. Pipeline (per source)

Extraction is done **in the Claude chat** (claude.ai), not through the API.

| Step | What happens | Output |
|---|---|---|
| 0. Prepare | Slice the PDF per module with `scripts/slice_pdf.py` (to be written); file names carry the book page range | `raw/<source>/slices/*.pdf` |
| 1. Extract | In the claude.ai Project (below): new chat per slice, upload the slice, ask for the extraction. Claude returns one JSON file | `domain/staging/<source>/<slice>.json` |
| 2. Commit as-is | Commit Claude's file **unchanged**: `data: extract <source> <slice> (#N)` | Machine version in git history |
| 3. Check | Check script: schema, ID patterns, references resolve, no `requires` cycles; later: evidence quote found on the cited page, lemma/POS | Check report |
| 4. Review | Correct the file by hand, set `status`, fill `review`, record `review_minutes`; commit: `data: review <source> <slice> (#N)` | Approved records |
| 5. Update registry | Export the list of approved IDs and titles (topics, concepts, lexemes) to the Project knowledge, so the next slice reuses them | Registry file |
| 6. Link | Book concepts ↔ PCIC items as `curriculum_ref` Relations (candidates by script, Claude proposes, Maks approves) [R3, R4] | Relations; levels with `basis: pcic` |
| 7. Merge | Approved staging records → `sources/` and `canonical/`; duplicates across sources merged, provenance kept, conflicts listed | Canonical files |
| 8. Release | Check passes → load into the database → tag `domain-vX.Y.Z` | Queryable domain |

**Why step 2 matters:** git then holds Claude's version and your corrected version of every slice. The difference
between them measures extraction quality per field and review effort, like post-editing effort in machine
translation [R5, R7], and it keeps the option of merging a future re-run with your corrections (§15).

**claude.ai Project setup.** One Project for extraction. Project knowledge: the bundled extraction schema
(`schemas/dist/textbook-extraction.json`, all `$ref`s resolved, made by a script), the extraction prompt
(`prompts/extract_textbook.md`), and the registry from step 5. Each slice gets a fresh chat with only its PDF, so
earlier slices do not fill the context.

**If the output gets cut off:** ask Claude to continue in a second file, or run two passes for that slice
(pass 1: units, introductions, topics, concepts, rules, common errors, examples; pass 2: lexemes and exercises)
and note it in `extraction.notes`.

**What the extraction prompt must say:**
- Fill the schema exactly; every record `status: draft`; one `extraction` block filled from the slice name and pages.
- Pages in `provenance.locator.pages` are the **printed** page numbers in the page header, not PDF pages.
- Add a short `evidence` quote for every extracted record.
- Explanations and rules in our own concise English; Spanish examples may be copied from an open-licence source.
- Reuse IDs from the registry; follow §5 for new ones.
- Mark anything not in the book `origin: generated` (alternative translations, common errors, answers).
- Propose `level` only with `basis: editorial`.
- What to skip (per source, §9).

## 9. Source 1: ¡Empecemos por aquí!

| | |
|---|---|
| Full title | *Beginning Spanish: ¡Empecemos por aquí!* — Jenny Ceciliano, Lisa Notman; Portland State University Library (PDXOpen), 2022 |
| Links | <https://pdxscholar.library.pdx.edu/pdxopen/41/> · DOI <https://doi.org/10.15760/pdxopen-33> |
| Licence | CC BY-NC 4.0. Some readings and exercises come from other OER with their own licences (listed in the book's appendix and "Incorporated OER" pages); those records get `provenance.licence` |
| File | `raw/Beginning Spanish ¡Empecemos por aquí!.pdf` — 598 PDF pages, born-digital (InDesign), clean text layer |
| Page offset | `pdf_page = book_page + 12` (front matter i–xii). The book page is printed in each page header |
| Structure | 6 chapters × 4 modules (A–D) + "Reflection and review" (with "Repaso de la lengua"). Each module has two **Lengua** grammar sections (1.1–6.8, 48 in total) with "I can …" objectives. Exercises are numbered per chapter |
| Answer key | **None.** All exercise answers are `answer_origin: generated` and must be reviewed |
| Variety | Latin American (*ustedes*); *vos* and *vosotros* shown as alternative forms |
| Level | US first year (Spanish 101–103). Spans A1–B1 by PCIC: chapters 1–2 mostly A1; preterite from 3.5, imperfect and present perfect in chapter 5 (A2); present subjunctive in chapter 6 (B1). PCIC decides |

**Format and slicing.** Keep the PDF; no conversion to Markdown. The text layer is clean, and claude.ai reads a PDF
as text **and** page images only up to 100 pages; above that it reads text only [R8]. Text-only loses the tables
(conjugation tables come out as jumbled fragments) and the gaps in exercises. A whole chapter (~90–100 pages) is also
far too much JSON for one answer. So the unit is the **module**:

- 30 slices: chapter opener + module A, modules B, C, D, and "Reflection and review" for each of the 6 chapters;
  9–26 pages each. Skip front matter, the appendix and the glossary (the glossary may help name areas later).
- Name: `ch01-a_p001-021.pdf` (book pages). Chapter 1: `ch01-a` 1–21, `ch01-b` 22–43, `ch01-c` 44–60,
  `ch01-d` 61–77, `ch01-review` 78–86. The script computes the rest from the PDF outline.

**What to extract per slice:**

| Extract | How |
|---|---|
| Units | Chapter, module, each Lengua section, vocabulary lists, review; with pages and the "I can …" objectives |
| Grammar | From the Lengua sections: topics, concepts, rules and exceptions (our words), paradigm tables as `forms`, the book's example sentences, common errors (`generated`) |
| Introductions | Every concept and vocabulary word, in order of appearance, with its unit |
| Vocabulary | Lexemes from the *Vocabulario* lists and words a Lengua section teaches explicitly; not footnote glosses |
| Exercises | Every numbered exercise as a record. Full items (gaps, answers, features) only for auto-checkable types: gap fill, multiple choice, matching, translation, vocabulary. Others: type and instruction only |
| Skip | Reading texts and dialogues, cultural notes, audio links, images, URLs, discussion prompts |

**Pilot:** `ch01-a` (book pages 1–21: alphabet and accents; subject pronouns, *ser*, *estar*). Measure review time
per page and adjust schemas, prompt and granularity before the next slice.

## 10. PCIC (Plan curricular del Instituto Cervantes)

- Primary basis for levels and codes (issue #1). One HTML page per component and level band; each numbered
  subsection is a two-column table, one column per level, with outlines under *Forma* / *Valores, significado* /
  *Distribución sintáctica*, short examples, asterisked wrong examples, variety notes in brackets and
  cross-references.
- **Parsed by script** from saved pages (no Claude for structure). Claude only writes `statement_en` paraphrases,
  spot-checked (20 per page).
- Components used: 2 Gramática (concept levels), 5 Funciones (function layer), 9 Nociones específicas (vocabulary
  by theme), later 4 Ortografía (accents in answer checking).
- PCIC gives levels, not order, and no explanations, exercises or full paradigms.
- Output: `domain/pcic/<component>.json` (PcicItem, Function records).

## 11. Review checklist

Per slice, in the staging file:

- [ ] Units: titles, numbers and pages match the book.
- [ ] Concepts: atomic (§3), right kind, summary and explanation correct and in our words; paradigm tables correct
      (accents!).
- [ ] Rules: everything the book states is there, exceptions included, nothing invented as `extracted`.
- [ ] Examples: Spanish correct (accents, ¿ ¡), translation natural, concept tags right.
- [ ] Generated content (common errors, alternative translations, answers) checked one by one.
- [ ] Exercises: every acceptable answer listed (with and without subject pronoun, accent variants where both are
      correct), gap markers right, features right.
- [ ] Lexemes: lemma form, POS, gender, gloss.
- [ ] IDs follow §5 and reuse the registry.
- [ ] `status` set on every record, `review` filled, `extraction.review_minutes` recorded.

Effort matched to risk: concepts, rules, explanations, errors, exercises 100% manual · PCIC paraphrases spot check ·
verb forms automatic (only UniMorph–Jehle conflicts reviewed) · Tatoeba pairs automatic filter plus a random sample.

## 12. Versioning

- **Schema set:** one version for all schemas together, in `schemas/VERSION` (semver, `0.x` until the A1 release).
  Every staging file records it in `extraction.schema_version`.
- **Domain data:** git tags `domain-vX.Y.Z` (`domain-v0.1.0` = A1, `v0.2.0` = A2, `v0.3.0` = B1).
- **Prompts:** versioned file names or a version line in the file; the version goes into `extraction.prompt`.

## 13. Content and licensing rules

| Content | Commercial book | Open-licence book (e.g. ¡Empecemos!) | PCIC |
|---|---|---|---|
| Structure: units, order, concepts, levels, lemmas | Store (facts) | Store | Codes, paths, levels |
| Explanations and rules | Our rewrite only | Our rewrite (consistency), with attribution | Our English paraphrase |
| Example sentences | New sentences only (`inspired_by` the source) | May reuse, with attribution | Private repo only; never shown to learners or published until permission (issue #17) |
| Exercises | Abstract templates only | May reuse items, with attribution | — |
| Source files | Never committed | Not committed (large; in `raw/`) | Saved pages in `raw/` |

- Learners never see commercial-book text verbatim; the repo and any published dataset contain none.
- Attribution lives in `Source` and `provenance`. Third-party OER inside a book keep their own licence
  (`provenance.licence`). SA licences mean published adaptations keep the same licence; avoid ND sources.
- Uploading sources to Claude passes copies to a third party: mention it in the thesis methods.

## 14. What other components need

| Query | Used by |
|---|---|
| `concept_bundle(id)`: explanation, forms, rules, errors, examples | Generator, checker, explanations, chat |
| `allowed_vocabulary(up_to_unit or learner, theme?, pos?)` | Generator (only words the learner has met) |
| `eligible_concepts(learner)`: introduced and `requires` satisfied | Pedagogical model |
| `examples(concept, correct_only, vocab_subset)` | Generator (few-shot), translation exercises |
| `common_errors(concept)` | Checker, explanations, distractors |
| `source_exercises(concept, type)` | Generator (templates) |
| `search(text)` | Explanations and chat (retrieval) |

These become functions in the backend's `domain` module; nothing else queries domain tables directly.

## 15. Deferred

- **Re-runs after a schema change.** Decide when it first happens. Options: (A) re-extract and review again;
  (B) migrate curated files with a script and ask Claude only for new fields; (C) three-way merge of the old Claude
  output, your corrected version and the new Claude output, keeping your corrections [R9]. Step 2 of §8 keeps all
  three possible.
- Evidence-quote check, lemma/POS check, overlap check against commercial books.
- Merge script, database load, embeddings.
- Further sources: Español 101/102 (with H5P), Entrada Libre (A2–B1), Tatoeba, kaikki.org, UniMorph/Jehle, ELELex.

## 16. Decisions

Carried over from Notion unit 01 (D101–D120), then new ones.

| ID | Decision |
|---|---|
| D101 | Two layers: canonical + source, linked by Introductions |
| D102 | JSON in git is the source of truth; the database is a build output (database choice: see `CLAUDE.md`) |
| D103 | Atomic concept as in §3; person/number stored as item features |
| D104 | `requires` (hard) separate from `builds_on` / `contrasts_with` (soft) |
| D105 | Two-stage reading idea kept in spirit: Claude reads the slice faithfully, then structures it in the same chat; extraction and interpretation errors are told apart at review |
| D106 | PCIC is the primary level basis; precedence §6 |
| D107 | Generated additions are marked `origin: generated` and reviewed |
| D108 | Stored explanations are our own concise wording; commercial-book text never stored or shown |
| D109 | Openly licensed textbook as the backbone; commercial books optional |
| D111 | Verb forms from UniMorph in a separate table; Jehle as cross-check; Wiktionary verb classes |
| D112 | Variety tag on rules, examples, senses, forms, exercises; target variety a setting, default `es-ES` |
| D113 | Relation names aligned with the L2 Network; all edges in one Relation table |
| D114 | Optional function layer from PCIC Funciones |
| D115 | ELELex as second basis for word levels |
| D116 | One importer or extraction per source; staging → merge → canonical |
| D117 | JSON + JSON Schema only; no object model; no CI checks for now |
| D119 | PCIC parsed by script from saved HTML |
| D120 | Učni načrt for context only, not for levels |
| D121 | **This README is the source of truth** for the domain model (3 Dec 2026) |
| D122 | Extraction via the Claude chat (claude.ai Project), one chat per slice, not the API |
| D123 | PDFs stay PDFs; ¡Empecemos! sliced per module (≤ 26 pages, under the 100-page limit for visual reading) |
| D124 | Provenance pages are printed book pages; `Source.page_offset` maps them to PDF pages |
| D125 | Claude's output is committed unchanged before review |
| D126 | Links between concepts, to PCIC and to functions are Relation records with `justification`/`confidence`; rules, errors and examples point to their concept, not the other way round |
| D127 | Book ↔ PCIC linking is a separate step after both are extracted (replaces D118's "PCIC codes attached during chapter extraction") |
| D128 | Lexeme IDs include the POS; IDs may contain Spanish lowercase letters |
| D129 | ¡Empecemos! has no answer key: all answers `generated` and reviewed |
| D130 | Re-running after schema changes is deferred (§15) |

## 17. Open questions

- **Target variety:** the first book is Latin American, the default target is `es-ES` (D112). Keep `es-ES`, or switch
  the default to `es-419` / `general` for v1?
- PCIC permission (issue #17) decides what PCIC text may be stored beyond codes and paraphrases.
- Which ¡Empecemos! slices are A1 is known only after PCIC linking.
- Granularity and the exercise item format are revisited after the pilot.
- Translation acceptability: many correct translations exist; LLM-proposed variants plus review, and the answer
  checker must accept beyond the list.

## 18. References

- [R1] Koedinger, Corbett, Perfetti (2012). The Knowledge-Learning-Instruction framework. *Cognitive Science* 36(5). <https://doi.org/10.1111/j.1551-6709.2012.01245.x>
- [R2] Ribeiro-Flucht, Chen (2026). The L2 Network: a CEFR grammar knowledge graph. SLiDE 2026. <https://aclanthology.org/2026.slide-1.13/>
- [R3] SSSOM mapping justification. <https://mapping-commons.github.io/sssom/mapping_justification>
- [R4] Matentzoglu et al. (2023). MapperGPT: LLMs for linking and mapping entities. <https://arxiv.org/abs/2310.03666>
- [R5] ExtractBench (2026): per-field evaluation of schema-based extraction. <https://arxiv.org/abs/2602.12247>
- [R6] Google LangExtract: source-grounded extraction. <https://github.com/google/langextract>
- [R7] Snover et al. (2006). A study of translation edit rate (TER/HTER). <https://aclanthology.org/www.mt-archive.info/AMTA-2006-Snover.pdf>
- [R8] Claude help centre: uploading files (PDF ≤ 100 pages: text and visuals; 101–1000 pages: text only). <https://support.claude.com/en/articles/8241126-upload-files-to-claude>
- [R9] Practice of keeping LLM output and human corrections as separate layers, e.g. <https://support.ivo.ai/articles/8798013191-preserving-manual-edits-when-updating-an-ai-field>

Further reading behind the design:
- Caufield et al. (2024). SPIRES: schema-driven knowledge extraction with LLMs (OntoGPT). *Bioinformatics* 40(3). <https://arxiv.org/abs/2304.02711>
- LinkML: an open data modelling framework (2025). <https://arxiv.org/abs/2511.16935>
- MUDIDI (2026): two-stage digitisation, transcription and structuring scored separately. <https://arxiv.org/abs/2606.09435>
- Moore, Schmucker, Mitchell, Stamper (2024). Automated generation and tagging of knowledge components (LLM matched 35–56%). L@S. <https://arxiv.org/abs/2405.20526>
- Prerequisite extraction from lecture text performs poorly without grounding (2026). <https://arxiv.org/abs/2602.17111>
- Wang et al. (2024). Human-LLM collaborative annotation through verification of LLM labels. CHI. <https://doi.org/10.1145/3613904.3641960>
- Docling technical report: PDF conversion with page provenance. <https://arxiv.org/abs/2408.09869>
- SchemaVer: versioning data schemas. <https://docs.snowplow.io/docs/api-reference/iglu/common-architecture/schemaver>
- W3C PROV-O. <https://www.w3.org/TR/prov-o/>
- Claude structured outputs (JSON Schema limits, if extraction ever moves to the API). <https://platform.claude.com/docs/en/build-with-claude/structured-outputs>
