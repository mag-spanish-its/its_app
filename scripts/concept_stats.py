"""Write statistics about the concepts of an enhanced textbook file to a Markdown file next to it.

Run it again after every edit of the JSON; the Markdown file is generated and not edited by hand.

Usage (from the repo root):
    python scripts/concept_stats.py domain/staging/diverso1-enhanced.json
Writes domain/staging/diverso1-stats.md.
"""

from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from statistics import mean, median

TYPES = {  # exercise type -> column header
    "gap_fill": "Gap fill",
    "multiple_choice": "Multiple choice",
    "matching": "Matching",
    "transform": "Transform",
    "word_order": "Word order",
    "classify": "Classify",
    "short_answer": "Short answer",
}
FEW = 5  # fewer main gaps than this is too little to estimate mastery
BANDS = [(0, 0, "none"), (1, 4, "1–4"), (5, 9, "5–9"), (10, 19, "10–19"), (20, 49, "20–49"), (50, 10**9, "50 or more")]


@dataclass
class Gap:
    """One answer the learner has to give."""

    exercise: dict
    lesson: str  # "4.2"
    targets: list[str]
    answers: list[str]
    guess: float | None  # chance of a blind guess; None when the answer is typed


@dataclass
class Concept:
    data: dict
    lesson: str
    main: list[Gap] = field(default_factory=list)
    extra: list[Gap] = field(default_factory=list)
    revisited: list[str] = field(default_factory=list)

    @property
    def id(self) -> str:
        return self.data["id"]

    @property
    def tracked(self) -> bool:
        return self.data["tracked"]

    def exercises(self) -> list[str]:
        return ids(self.main)

    def typed(self) -> int:
        return sum(g.guess is None for g in self.main)

    def guess(self) -> float:
        return mean(g.guess or 0 for g in self.main) if self.main else 0


def ids(gaps: list[Gap]) -> list[str]:
    """Exercise ids of the gaps, each once, in book order."""
    return list(dict.fromkeys(g.exercise["id"] for g in gaps))


def guess_chance(exercise: dict, item: dict, answers: list[str]) -> float | None:
    """Accepted answers / choices, or None when the learner types the answer.

    A word bank of infinitives for conjugated answers offers no choice to pick from, so it counts as typed.
    """
    choices = item.get("options") or exercise.get("word_bank") or []
    choices = {c.lower() for c in choices}
    accepted = {a.lower() for a in answers} & choices
    return len(accepted) / len(choices) if accepted else None


class Book:
    """The file with its gaps sorted by concept. first_seen: word id -> (lesson, concept or group) that teaches it first."""

    def __init__(self, doc: dict) -> None:
        self.doc = doc
        self.units = doc["units"]
        self.lessons = [(f"{u['number']}.{n}", u, l) for u in self.units for n, l in enumerate(u["lessons"], 1)]
        self.concepts = {c["id"]: Concept(c, code) for code, _, l in self.lessons for c in l.get("concepts", [])}
        self.groups = [(code, g) for code, _, l in self.lessons for g in l.get("vocabulary", [])]
        self.exercises = [(code, e) for code, _, l in self.lessons for e in l.get("exercises", [])]
        self.first_seen: dict[str, tuple[str, str]] = {}
        for code, _, lesson in self.lessons:
            for entry in lesson.get("vocabulary", []) + lesson.get("concepts", []):
                for word in entry.get("words", []):
                    self.first_seen.setdefault(word["id"], (code, entry["id"]))
        self.group_words = {w["id"] for _, g in self.groups for w in g["words"]}
        self.gaps: list[Gap] = []
        for code, exercise in self.exercises:
            for item in exercise["items"]:
                for answers, targets in zip(item["answers"], item["targets"]):
                    gap = Gap(exercise, code, targets, answers, guess_chance(exercise, item, answers))
                    self.gaps.append(gap)
                    for n, cid in enumerate(targets):
                        (self.concepts[cid].extra if n else self.concepts[cid].main).append(gap)
        for code, _, lesson in self.lessons:
            for cid in lesson.get("revisits", []):
                self.concepts[cid].revisited.append(code)


    def new_words(self, lesson: str) -> int:
        """Words first taught in a lesson ("4.2") or a unit ("4.")."""
        return sum(code == lesson or (lesson.endswith(".") and code.startswith(lesson)) for code, _ in self.first_seen.values())


def table(head: list[str], rows: list[list], align: str = "") -> list[str]:
    """Markdown table. align: one letter per column, l or r (default l)."""
    align = align.ljust(len(head), "l")
    cell = lambda value: "" if value in (None, 0) else str(value).replace("|", "\\|").replace("\n", " ")
    lines = ["| " + " | ".join(head) + " |", "|" + "|".join("---:" if a == "r" else "---" for a in align) + "|"]
    return lines + ["| " + " | ".join(cell(v) for v in row) + " |" for row in rows] + [""]


def total(number: int) -> str:
    return f"**{number:,}**"


def percent(part: float, whole: float = 1) -> str:
    return f"{part / whole:.0%}" if whole else "–"


def count(number: int, word: str) -> str:
    return f"{number} {word}" + ("" if number == 1 else "s")


def code(cid: str) -> str:
    return f"`{cid}`"


def by_type(gaps: list[Gap]) -> dict[str, list[Gap]]:
    found = defaultdict(list)
    for gap in gaps:
        found[gap.exercise["type"]].append(gap)
    return {t: found[t] for t in TYPES if t in found}


def overview(book: Book) -> list[str]:
    concepts = list(book.concepts.values())
    tracked = [c for c in concepts if c.tracked]
    main = [g for g in book.gaps if g.targets]
    typed = sum(g.guess is None for g in book.gaps)
    out = ["## 1. Overview", ""]
    out += table(["", "Count", "Notes"], [
        ["Concepts", len(concepts), f"{len(tracked)} tracked by BKT, {len(concepts) - len(tracked)} content only"],
        ["Rules", sum(len(c.data["rules"]) for c in concepts), f"{sum(len(r.get('examples', [])) for c in concepts for r in c.data['rules']):,} examples"],
        ["Exercises", len(book.exercises), f"{sum('vocabulary' in e for _, e in book.exercises)} also practise a word group"],
        ["Items", f"{sum(len(e['items']) for _, e in book.exercises):,}", "one sentence or question"],
        ["Gaps", f"{len(book.gaps):,}", f"{len(main):,} practise a concept, {len(book.gaps) - len(main):,} only vocabulary or nothing listed"],
        ["Typed gaps", typed, f"{percent(typed, len(book.gaps))} of all gaps; the rest are picked from choices"],
        ["Gaps for tracked concepts", sum(len(c.main) for c in tracked), f"average {mean(len(c.main) for c in tracked):.1f} per tracked concept, median {median(len(c.main) for c in tracked):g}"],
        ["Gaps needing 2 or more concepts", sum(len(g.targets) > 1 for g in book.gaps), ""],
        ["Word groups", len(book.groups), ""],
        ["Words", len(book.first_seen), f"{len(book.group_words)} in word groups, {len(book.first_seen) - len(book.group_words)} only in concepts; each counted once"],
    ], "lr")

    out += ["### How much practice the concepts have", "", "Number of concepts by their number of main gaps.", ""]
    rows = []
    for low, high, label in BANDS:
        inside = [c for c in concepts if low <= len(c.main) <= high]
        rows.append([label, sum(c.tracked for c in inside), sum(not c.tracked for c in inside), len(inside)])
    out += table(["Main gaps", "Tracked", "Content only", "All"], rows, "lrrr")

    out += ["### By kind", ""]
    rows = []
    for kind in dict.fromkeys(c.data["kind"] for c in concepts):
        of = [c for c in concepts if c.data["kind"] == kind]
        gaps = [g for c in of for g in c.main]
        rows.append([kind, len(of), sum(c.tracked for c in of), len(ids(gaps)), len(gaps), f"{len(gaps) / len(of):.1f}"])
    out += table(["Kind", "Concepts", "Tracked", "Exercises", "Main gaps", "Gaps per concept"], rows, "lrrrrr")

    out += ["### By exercise type", ""]
    rows = []
    for kind, gaps in by_type(book.gaps).items():
        picked = [g.guess for g in gaps if g.guess is not None]
        practised = {g.targets[0] for g in gaps if g.targets}
        rows.append([TYPES[kind], len(ids(gaps)), sum(len(e["items"]) for _, e in book.exercises if e["type"] == kind), len(gaps),
                     len(gaps) - len(picked), len(picked), percent(sum(picked), len(picked)) if picked else "–", len(practised)])
    unused = [TYPES[t].lower() for t in TYPES if t not in by_type(book.gaps)]
    out += table(["Type", "Exercises", "Items", "Gaps", "Typed", "Picked", "Guess chance when picked", "Concepts practised"], rows, "lrrrrrrr")
    if unused:
        out += [f"Allowed by the schema but not used in this book: {', '.join(unused)}.", ""]

    out += ["### By unit", ""]
    rows = []
    for unit in book.units:
        prefix = f"{unit['number']}."
        new = [c for c in concepts if c.lesson.startswith(prefix)]
        own = [e for code_, e in book.exercises if code_.startswith(prefix)]
        gaps = [g for g in book.gaps if g.lesson.startswith(prefix)]
        older = sum(bool(g.targets) and not book.concepts[g.targets[0]].lesson.startswith(prefix) for g in gaps)
        rows.append([f"{unit['number']}. {unit['title']}", unit["title_en"], len(new), sum(c.tracked for c in new), len(own), sum(len(e["items"]) for e in own), len(gaps), older, book.new_words(prefix)])
    sums = [total(sum(r[n] for r in rows)) for n in range(2, 9)]
    out += table(["Unit", "English", "New concepts", "Tracked", "Exercises", "Items", "Gaps", "Gaps on older units", "New words"], rows + [["**Total**", ""] + sums], "llrrrrrrr")
    return out


def attention(book: Book) -> list[str]:
    tracked = [c for c in book.concepts.values() if c.tracked]
    name = lambda c, why: f"- {code(c.id)} ({c.lesson}): {why}"
    out = ["## 2. What needs attention", "", "The first four lists cover tracked concepts, because only they need evidence.", ""]

    few = sorted((c for c in tracked if len(c.main) < FEW), key=lambda c: len(c.main))
    out += [f"**Fewer than {FEW} main gaps ({len(few)}).** Too little to estimate mastery; write or generate exercises for these first.", ""]
    out += [name(c, count(len(c.main), "gap") + (f", and helps in {len(c.extra)} more" if c.extra else "")) for c in few] + [""]

    one = [c for c in tracked if len(c.main) >= FEW and len(c.exercises()) == 1]
    out += [f"**Practised in a single exercise ({len(one)}).** A learner who has done it has nothing left to practise with.", ""]
    out += [name(c, f"{len(c.main)} gaps, all in {code(c.exercises()[0])}") for c in one] + [""]

    picked = [c for c in tracked if len(c.main) >= FEW and c.typed() == 0]
    out += [f"**Never typed, only picked from choices ({len(picked)}).** Right answers say less, because they can be guessed.", ""]
    out += [name(c, f"{len(c.main)} gaps, average guess chance {percent(c.guess())}") for c in picked] + [""]

    last = f"{book.units[-1]['number']}."
    earlier = [c for c in tracked if not c.lesson.startswith(last)]
    once = [c for c in earlier if all(g.lesson.split(".")[0] == c.lesson.split(".")[0] for g in c.main)]
    out += [f"**Never the main concept again after the unit that teaches it ({len(once)} of {len(earlier)}, last unit left out).** Reviews of these need new exercises: "
            + ", ".join(code(c.id) for c in once) + ".", ""]

    silent = [c for c in book.concepts.values() if not c.main]
    if silent:
        out += [f"**No exercise at all ({len(silent)}).** {'All are content only, so this is expected' if not any(c.tracked for c in silent) else 'Some of these are tracked'}: "
                + ", ".join(code(c.id) for c in silent) + ".", ""]

    loose = [(where, e, sum(not any(i["targets"]) for i in e["items"])) for where, e in book.exercises if "vocabulary" not in e]
    loose = [row for row in loose if row[2]]
    if loose:
        out += ["**Items that practise no concept and no word group.** They need a target, or can be removed.", ""]
        out += [f"- {code(e['id'])} ({where}): {n} of {len(e['items'])} items – *{e['instruction_en'].split(' [')[0]}*" for where, e, n in loose] + [""]
    return out


def all_concepts(book: Book) -> list[str]:
    out = ["## 3. All concepts", "", "In learning order. *Helps in* = gaps where the concept is needed but is not the main one.", ""]
    rows = []
    for n, c in enumerate(book.concepts.values(), 1):
        d = c.data
        rows.append([n, code(c.id), d["title_en"], d["kind"], "yes" if c.tracked else "–", c.lesson, ", ".join(map(str, d["pages"])), len(d["rules"]),
                     sum(len(r.get("examples", [])) for r in d["rules"]), len(d.get("words", [])), len(c.exercises()) or "0", len(c.main) or "0", len(c.extra), c.typed(), len(c.main) - c.typed(), percent(c.guess()) if c.main else "–"])
    return out + table(["#", "Concept", "English", "Kind", "Tracked", "Lesson", "Pages", "Rules", "Examples", "Words", "Exercises", "Main gaps", "Helps in", "Typed", "Picked", "Avg. guess"],
                       rows, "rllllllrrrrrrrrr")


def types_per_concept(book: Book) -> list[str]:
    used = [t for t in TYPES if t in by_type(book.gaps)]
    out = ["## 4. Exercise types per concept", "", "Exercises, with main gaps in brackets: `3 (24)` = 24 gaps in 3 exercises.", ""]
    rows = []
    for c in book.concepts.values():
        found = by_type(c.main)
        rows.append([code(c.id)] + [f"{len(ids(found[t]))} ({len(found[t])})" if t in found else "" for t in used] + [len(found) or "0"])
    return out + table(["Concept"] + [TYPES[t] for t in used] + ["Types"], rows, "l" + "r" * (len(used) + 1))


def units_per_concept(book: Book) -> list[str]:
    numbers = [str(u["number"]) for u in book.units]
    out = ["## 5. Where each concept is practised", "", "Main gaps per unit. **Bold** = the unit that teaches it. *Revisited* = lessons that bring it back according to the book.", ""]
    rows = []
    for c in book.concepts.values():
        counts = Counter(g.lesson.split(".")[0] for g in c.main)
        home = c.lesson.split(".")[0]
        rows.append([code(c.id)] + [f"**{counts[n]}**" if n == home else counts[n] for n in numbers] + [", ".join(c.revisited)])
    return out + table(["Concept"] + [f"U{n}" for n in numbers] + ["Revisited"], rows, "l" + "r" * len(numbers))


def pairs(book: Book) -> list[str]:
    counts = Counter((g.targets[0], other) for g in book.gaps for other in g.targets[1:])
    out = ["## 6. Concepts practised together", "", "Gaps that need more than one concept. A wrong answer counts against the main one, unless the error points to the other.", ""]
    return out + table(["Main concept", "Also needs", "Gaps"], [[code(a), code(b), n] for (a, b), n in counts.most_common()], "llr")


def lessons(book: Book) -> list[str]:
    out = ["## 7. Lessons", "", "The lesson numbers used in this file, with what each lesson teaches.", ""]
    rows = []
    for where, _, lesson in book.lessons:
        gaps = [g for g in book.gaps if g.lesson == where]
        rows.append([where, lesson["title"], lesson["title_en"], ", ".join(code(c["id"]) for c in lesson.get("concepts", [])),
                     book.new_words(where), len(lesson.get("exercises", [])), len(gaps)])
    return out + table(["Lesson", "Title", "English", "New concepts", "New words", "Exercises", "Gaps"], rows, "llllrrr")


def word_groups(book: Book) -> list[str]:
    out = ["## 8. Word groups", "", "Vocabulary is linked per exercise, not per gap, so the gaps column counts all gaps of those exercises.", ""]
    rows = []
    for where, group in book.groups:
        used = [e["id"] for _, e in book.exercises if group["id"] in e.get("vocabulary", [])]
        rows.append([code(group["id"]), group["topic_en"], where, group["page"], len(group["words"]), len(used) or "0", sum(g.exercise["id"] in used for g in book.gaps), ", ".join(map(code, used))])
    return out + table(["Word group", "English", "Lesson", "Page", "Words", "Exercises", "Gaps", "Which"], rows, "lllrrrrl")


def concept_words(book: Book) -> list[str]:
    out = ["## 9. Words taught by concepts", "", "Words a concept is about, in dictionary form. **Bold** = taught here first; the others were already in an earlier concept or word group.", ""]
    rows = []
    for c in book.concepts.values():
        words = c.data.get("words", [])
        if words:
            new = [w for w in words if book.first_seen[w["id"]][1] == c.id]
            rows.append([code(c.id), c.lesson, len(words), len(new), ", ".join(f"**{w['es']}**" if w in new else w["es"] for w in words)])
    none = [c for c in book.concepts.values() if not c.data.get("words")]
    return out + table(["Concept", "Lesson", "Words", "New", "Which"], rows, "llrrl") + [f"Without words of their own ({len(none)}): " + ", ".join(code(c.id) for c in none) + ".", ""]


def details(book: Book) -> list[str]:
    out = ["## 10. Every concept in detail", "", "Exercises are listed with their number of gaps for this concept. The exercise id gives the page and number in the book: `p147-3` = p. 147, exercise 3.", ""]
    listing = lambda gaps: ", ".join(f"{code(e)} ({n})" for e, n in Counter(g.exercise["id"] for g in gaps).items())
    for unit in book.units:
        own = [c for c in book.concepts.values() if c.lesson.startswith(f"{unit['number']}.")]
        out += [f"### Unit {unit['number']} – {unit['title']}", ""]
        for c in own:
            d = c.data
            examples = sum(len(r.get("examples", [])) for r in d["rules"])
            out += [f"#### {d['title']}", "",
                    f"{d['title_en']} · {code(c.id)} · {code(d['id_en'])}", "",
                    f"- **About:** {d['kind']}, {'tracked' if c.tracked else 'content only'}, lesson {c.lesson}, p. {', '.join(map(str, d['pages']))}; {count(len(d['rules']), 'rule')}, {count(examples, 'example')}"]
            if d.get("words"):
                out += ["- **Words:** " + ", ".join(f"{w['es']} ({w['en']})" for w in d["words"])]
            if c.main:
                distinct = len({g.answers[0].lower() for g in c.main})
                out += [f"- **Main gaps:** {len(c.main)} in {count(len(c.exercises()), 'exercise')}; {c.typed()} typed, {len(c.main) - c.typed()} picked; {count(distinct, 'different answer')}; average guess chance {percent(c.guess())}"]
                out += [f"  - {TYPES[t]}: {listing(gaps)}" for t, gaps in by_type(c.main).items()]
            else:
                out += ["- **Main gaps:** none"]
            if c.extra:
                out += [f"- **Helps in:** {count(len(c.extra), 'gap')}: {listing(c.extra)}"]
            together = Counter(other for g in c.main + c.extra for other in g.targets if other != c.id)
            if together:
                out += ["- **Together with:** " + ", ".join(f"{code(o)} ({n})" for o, n in together.most_common())]
            if c.revisited:
                out += [f"- **Revisited in:** {', '.join(c.revisited)}"]
            out += [""]
        if not own:
            out += ["No new concepts.", ""]
    return out


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    source = Path(sys.argv[1])
    doc = json.loads(source.read_text(encoding="utf-8"))
    if "based_on" not in doc:
        print(f"{source} is not an enhanced file: the extraction does not say which concept a gap practises")
        return 1
    book = Book(doc)
    out = [f"# {doc['book']['title']}: concept statistics", "",
           f"Generated from `{source.name}` by `scripts/concept_stats.py`. Do not edit; run the script again after changing the JSON.", "",
           "**How to read the numbers**", "",
           "- **Gap** = one answer the learner gives. An item can have several; an item without `___` counts as one.",
           "- **Main gap** of a concept = a gap where it is the first target, so the answer counts as evidence for it. Every gap has at most one main concept.",
           "- **Exercises** of a concept = exercises with at least one main gap for it. One exercise can count for several concepts, so these do not add up to the number of exercises.",
           "- **Picked** = the answer is among the options or in the word bank. **Typed** = the learner writes it.",
           "- **Guess chance** = accepted answers ÷ choices. In averages per concept a typed gap counts as 0%.",
           "- **Lesson** 4.2 = unit 4, second lesson (names in section 7).", ""]
    sections = []
    for section in (overview, attention, all_concepts, types_per_concept, units_per_concept, pairs, lessons, word_groups, concept_words, details):
        sections += section(book)
    titles = [line.removeprefix("## ") for line in sections if line.startswith("## ")]
    links = [f"[{t}](#{t.lower().replace('.', '').replace(' ', '-')})" for t in titles]
    out += ["**Contents:** " + " · ".join(links), ""] + sections
    target = source.with_name(source.stem.removesuffix("-enhanced") + "-stats.md")
    target.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {target}: {len(book.concepts)} concepts, {len(book.gaps)} gaps")
    return 0


if __name__ == "__main__":
    sys.exit(main())
