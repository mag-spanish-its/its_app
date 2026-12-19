# CLAUDE.md — Spanish ITS (`its_app`)

Instructions for AI coding agents working in this repository. Keep this file short and true: update it when a rule changes or an agent repeats a mistake.

## Project
- **What:** master's thesis project, an intelligent tutoring system (ITS) for learning Spanish, levels A1–B1. Faculty of Computer and Information Science, University of Ljubljana; mentor doc. dr. Matej Guid.
- **Research first:** every generated exercise, grade and explanation must stay traceable to the concepts, rules and sources it came from. Do not take shortcuts that break traceability.
- **Owner:** @maksklemencic (sole developer, always the assignee and reviewer).
- **Main repo:** `mag-spanish-its/its_app` — a monorepo: domain data, backend and frontend live here together.
- **Documentation:** the **domain model's source of truth is [`domain/README.md`](domain/README.md)** (data model, IDs, extraction pipeline, licensing rules, decisions). Read it before any domain work and update it in the same PR when a domain decision changes. Everything else lives in Notion → *Master Thesis / Spanish ITS*: the *Spine* page holds scope and project-wide decisions; unit pages hold the other designs (the Notion domain pages are superseded by the README). Do not edit Notion unless asked; if your work changes a documented decision, say so in the PR.

## Stack (current decisions)
- Backend: TypeScript on Cloudflare Workers (Hono, Zod, Drizzle; Postgres via Hyperdrive). Frontend: React + TypeScript (later). Database: PostgreSQL + pgvector.
- Offline tooling (`scripts/`: import, extraction, checks, lemma/POS validation) is Python. JSON Schema is the language-neutral contract between the two; generate TS types/validators from it rather than redefining entities by hand.
- Domain data: JSON files described by JSON Schema (`schemas/`). No Python object model for domain data yet.
- The four ITS models: **domain**, **learner**, **pedagogical**, **communication** (UI). Keep code for each in its own module.

## Repository layout (update as it changes)
| Path | Contents |
|---|---|
| `schemas/` | JSON Schemas: `textbook.schema.json` (extraction) and `textbook-enhanced.schema.json` (what the app uses) |
| `domain/README.md` | Source of truth for the domain model |
| `domain/staging/` | Per book: `<book>.json` (extraction, do not edit), `<book>-enhanced.json` (in use, edit this), `<book>-changes.md` (what changed) and `<book>-stats.md` (generated) |
| `domain/sources/` | Approved source-layer records after merge |
| `domain/canonical/` | Merged, reviewed domain data |
| `domain/pcic/` | Parsed PCIC items |
| `scripts/` | Importers, extraction, merge, check, load |
| `prompts/` | Versioned LLM prompts |
| `backend/` | Cloudflare Worker: API and ITS model code (empty for now) |
| `frontend/` | React app (empty for now) |
| `raw/` | Source pages and PDFs, git-ignored |

Keep backend and frontend self-contained (own dependency files, own Dockerfile/build) so each can be deployed from its folder.

## Commands
Run from the repo root. Add exact commands here (install, test, lint, check script) as soon as they exist. Never invent commands that are not listed.
- Install script dependencies: `python -m pip install -r scripts/requirements.txt`
- Slice a textbook PDF per module (dry run first): `python scripts/slice_pdf.py --dry-run`, then `python scripts/slice_pdf.py`
- Check a textbook file (extraction or enhanced): `python scripts/check_textbook.py domain/staging/diverso1-enhanced.json`
- Regenerate the concept statistics (after every edit of the enhanced file): `python scripts/concept_stats.py domain/staging/diverso1-enhanced.json`

## Working on an issue
When asked to "work on #N":
1. Read the issue: title, body, type, "Done when", parent epic, linked Notion page. If the scope is unclear or clearly bigger than one PR, ask before writing code.
2. Start from an up-to-date main: `git switch main && git pull`.
3. Create a branch named by issue type:
   - Feature, Task, Epic → `feature/<N>-<slug>`
   - Bug, Hotfix → `bugfix/<N>-<slug>`
   - `<N>` is the issue number without `#`; `<slug>` is 2–5 lowercase words from the title, joined by hyphens.
   - Examples: `feature/12-json-schemas`, `bugfix/31-wrong-verb-form`.
   - Must match `^(feature|bugfix)/[0-9]+(-[a-z0-9]+)+$`.
4. **Do not commit or push.** Make the changes and leave them uncommitted; Maks reviews and commits himself. When reporting, group the changes into small, logical commits and suggest the messages (Conventional Commits): `type: short summary (#N)`, e.g. `feat: add concept schema (#12)`. Types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `data`.
5. Check before handing over: run the tests and the domain check script once they exist. Report failures instead of hiding them.
6. Only when Maks asks, open a PR to `main` from his pushed branch:
   - Title: issue title + ` (#N)`.
   - Body: what changed; how to test (concrete steps for Maks); `Closes #N`; open questions or limitations; Notion pages that may need updating.
   - Assignee: `maksklemencic`.
7. Stop there. **Do not merge.** Maks reviews and tests the code himself, then merges.
8. Report back: branch name, PR link, how to test, and any tag reminder (see below).

## Never, unless explicitly asked
- Commit or push anything (Maks commits and pushes himself), and never directly to `main`.
- Merge a PR, force-push, or rewrite history on a pushed branch.
- Delete branches, issues or data.
- Mark domain data `status: approved` — only Maks approves.
- Commit anything from `raw/`, secrets or `.env` files.
- Add dependencies, change JSON Schemas, or change repo settings and rulesets without mentioning it in the PR.

## Creating issues
- Only create issues for real deliverables. Show the draft and ask before creating, unless told to create directly.
- Always set: title (short, imperative), **issue type** (Epic, Feature, Bug, Task or Hotfix — the type, not just a label), description, assignee `maksklemencic`, project **App**.
- Description template: context (1–2 sentences) · what to do · **Done when** (testable) · depends on · links (Notion page).
- Set fields only when sure: Priority (Urgent, High, Medium, Low) and Effort (High, Medium, Low). Leave dates empty unless given.
- Attach work items as sub-issues of their epic.

## Tags and releases
Agents do not create tags unless asked. Remind Maks in the report when one is due:
- **Model tags** when a milestone of one ITS model is merged: `domain-vX.Y.Z`, `learner-vX.Y.Z`, `pedagogy-vX.Y.Z`, `communication-vX.Y.Z`. Domain data: `domain-v0.1.0` = A1, `v0.2.0` = A2, `v0.3.0` = B1.
- **App releases** `vX.Y.Z` (semver) with GitHub release notes when a usable version of the whole app is ready, e.g. before a user study or evaluation run.
- Suggest a tag whenever an epic is closed, a level is completed, or an experiment is about to be run (reproducibility).

## Content and licensing rules
- Open-licence sources keep attribution in `provenance`.
- PCIC: permission requested. For what may be stored, follow §13 of the first `domain/README.md` (commit `9937e8b`).

## When stuck
Ask a specific question instead of guessing requirements. If a test or check fails for reasons outside the issue, report it rather than working around it.
