"""Check a textbook file: the extraction (diverso1.json) or the enhanced version (diverso1-enhanced.json).

Validates the file against its schema in schemas/ with a small built-in validator (no extra
dependency), then checks what the schema cannot:
- concept ids are unique and every exercise points to existing concepts;
- each item has one answer list per ``___`` gap (or one list when it has no gap);
- multiple_choice items have options and their answers are among them;
- no empty or padded strings in answers.

A file with "based_on" is an enhanced one and is also checked for:
- unique exercise, item and word group ids;
- one id per word: the same id always has the same es and en, and no es and en have two ids;
- every Spanish list having an English one of the same length, and unique English ids;
- one target list per answer list, pointing to concepts taught in the same or an earlier lesson;
- classify and matching answers that are in the word bank.
It prints warnings (not errors) for items that practise nothing the file teaches, instructions that
mention a picture, recording or the class, and tracked concepts with few items.

Usage (from the repo root):
    python scripts/check_textbook.py domain/staging/diverso1.json
    python scripts/check_textbook.py domain/staging/diverso1-enhanced.json
Exit code 1 when there are errors.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = REPO_ROOT / "schemas"
TYPES = {"object": dict, "array": list, "string": str, "integer": int, "boolean": bool}
FEW_ITEMS = 5  # a tracked concept with fewer main items than this gets a warning
MEDIA = re.compile(r"\b(mira|escucha|foto|fotografía|dibujo|mapa|plano|imagen|imágenes|compañero|cuaderno|internet|página|párrafo)\w*", re.I)


def resolve(schema: dict, ref: str) -> dict:
    node = schema
    for part in ref.removeprefix("#/").split("/"):
        node = node[part]
    return node


def validate(value, node: dict, path: str, root: dict, errors: list[str]) -> None:
    if "$ref" in node:
        validate(value, resolve(root, node["$ref"]), path, root, errors)
        node = {k: v for k, v in node.items() if k != "$ref"}
    expected = node.get("type")
    if expected and (not isinstance(value, TYPES[expected]) or (expected == "integer" and isinstance(value, bool))):
        errors.append(f"{path}: expected {expected}")
        return
    if "enum" in node and value not in node["enum"]:
        errors.append(f"{path}: {value!r} is not one of {node['enum']}")
    if isinstance(value, str):
        if not value.strip():
            errors.append(f"{path}: empty string")
        if "pattern" in node and not re.search(node["pattern"], value):
            errors.append(f"{path}: {value!r} does not match {node['pattern']}")
    if isinstance(value, dict):
        props = node.get("properties", {})
        for key in node.get("required", []):
            if key not in value:
                errors.append(f"{path}: missing {key}")
        for key, needed in node.get("dependentRequired", {}).items():
            if key in value:
                errors.extend(f"{path}: {key} without {other}" for other in needed if other not in value)
        if node.get("additionalProperties") is False:
            errors.extend(f"{path}: unknown key {key}" for key in value if key not in props)
        if len(value) < node.get("minProperties", 0):
            errors.append(f"{path}: too few properties")
        for key, sub in value.items():
            if key in props:
                validate(sub, props[key], f"{path}.{key}", root, errors)
    if isinstance(value, list):
        if len(value) < node.get("minItems", 0):
            errors.append(f"{path}: fewer than {node['minItems']} items")
        if "items" in node:
            for i, sub in enumerate(value):
                validate(sub, node["items"], f"{path}[{i}]", root, errors)


def check_content(doc: dict, errors: list[str]) -> dict[str, int]:
    lessons = [(u, l) for u in doc.get("units", []) for l in u.get("lessons", [])]
    ids: dict[str, str] = {}
    for unit, lesson in lessons:
        for concept in lesson.get("concepts", []):
            where = f"unit {unit['number']}, {lesson['title']}"
            if concept["id"] in ids:
                errors.append(f"concept id {concept['id']} used twice ({ids[concept['id']]} and {where})")
            ids[concept["id"]] = where

    stats = {"units": len(doc.get("units", [])), "concepts": len(ids), "words": 0, "exercises": 0, "items": 0}
    for unit, lesson in lessons:
        stats["words"] += sum(len(group["words"]) for group in lesson.get("vocabulary", []))
        for exercise in lesson.get("exercises", []):
            stats["exercises"] += 1
            tag = f"unit {unit['number']}, p. {exercise['page']}, ex. {exercise['number']}"
            for cid in exercise.get("concepts", []):
                if cid not in ids:
                    errors.append(f"{tag}: unknown concept {cid}")
            for n, item in enumerate(exercise.get("items", []), start=1):
                stats["items"] += 1
                gaps = item["text"].count("___")
                if exercise["type"] == "multiple_choice":
                    if len(item["answers"]) != 1:
                        errors.append(f"{tag}, item {n}: multiple_choice needs exactly one answer list")
                    if not item.get("options"):
                        errors.append(f"{tag}, item {n}: multiple_choice without options")
                    elif any(a not in item["options"] for a in item["answers"][0]):
                        errors.append(f"{tag}, item {n}: answer is not one of the options")
                elif len(item["answers"]) != max(1, gaps):
                    errors.append(f"{tag}, item {n}: {gaps} gap(s) but {len(item['answers'])} answer list(s)")
                for answer in (a for group in item["answers"] for a in group):
                    if "___" in answer or answer != answer.strip():
                        errors.append(f"{tag}, item {n}: suspicious answer {answer!r}")
    return stats


def check_translations(doc: dict, errors: list[str]) -> None:
    """Every Spanish list has an English one of the same length; English ids are unique."""

    def walk(node, path: str) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                twin = node.get(f"{key}_en")
                if isinstance(value, list) and isinstance(twin, list) and len(value) != len(twin):
                    errors.append(f"{path}.{key}: {len(value)} in Spanish but {len(twin)} in English")
                if key == "goals":
                    for goal in sorted(value.keys() | twin.keys()):
                        if len(value.get(goal, [])) != len(twin.get(goal, [])):
                            errors.append(f"{path}.goals.{goal}: {len(value.get(goal, []))} in Spanish but {len(twin.get(goal, []))} in English")
                walk(value, f"{path}.{key}")
        elif isinstance(node, list):
            for i, sub in enumerate(node):
                walk(sub, f"{path}[{i}]")

    walk(doc, "$")
    seen: set[str] = set()
    for lesson in (l for u in doc["units"] for l in u["lessons"]):
        for entry in lesson.get("concepts", []) + lesson.get("vocabulary", []):
            if entry["id_en"] in seen:
                errors.append(f"English id {entry['id_en']} used twice")
            seen.add(entry["id_en"])


def check_words(doc: dict, errors: list[str]) -> int:
    """A word may appear in several places but is one vocabulary card. Returns the number of different words."""
    by_id: dict[str, tuple[str, str]] = {}
    by_text: dict[tuple[str, str], str] = {}
    for lesson in (l for u in doc["units"] for l in u["lessons"]):
        for entry in lesson.get("concepts", []) + lesson.get("vocabulary", []):
            listed = [word["id"] for word in entry.get("words", [])]
            errors.extend(f"{entry['id']}: word {wid} listed twice" for wid in sorted({w for w in listed if listed.count(w) > 1}))
            for word in entry.get("words", []):
                text = (word["es"], word["en"])
                if by_id.setdefault(word["id"], text) != text:
                    errors.append(f"{entry['id']}: word {word['id']} is {text} here but {by_id[word['id']]} elsewhere")
                if by_text.setdefault(text, word["id"]) != word["id"]:
                    errors.append(f"{entry['id']}: {text} has two ids, {word['id']} and {by_text[text]}")
    return len(by_id)


def check_enhanced(doc: dict, errors: list[str], warnings: list[str]) -> None:
    lessons = [(u, l) for u in doc["units"] for l in u["lessons"]]
    taught = {c["id"]: n for n, (_, l) in enumerate(lessons) for c in l.get("concepts", [])}
    groups = {g["id"]: n for n, (_, l) in enumerate(lessons) for g in l.get("vocabulary", [])}
    tracked = {c["id"]: 0 for _, l in lessons for c in l.get("concepts", []) if c["tracked"]}
    seen: set[str] = set()

    def unique(value: str, what: str) -> None:
        if value in seen:
            errors.append(f"{what} id {value} used twice")
        seen.add(value)

    for n, (unit, lesson) in enumerate(lessons):
        where = f"unit {unit['number']}, {lesson['title']}"
        for group in lesson.get("vocabulary", []):
            unique(group["id"], "word group")
        for cid in lesson.get("revisits", []):
            if taught.get(cid, n) >= n:
                errors.append(f"{where}: revisits {cid}, which is not taught in an earlier lesson")
        for exercise in lesson.get("exercises", []):
            tag = f"{where}, {exercise['id']}"
            unique(exercise["id"], "exercise")
            bare = re.sub(r"\[.*\]", "", exercise["instruction"], flags=re.S)
            if MEDIA.search(bare):
                warnings.append(f"{tag}: instruction mentions '{MEDIA.search(bare).group(0)}'")
            for gid in exercise.get("vocabulary", []):
                if groups.get(gid, n + 1) > n:
                    errors.append(f"{tag}: word group {gid} is missing or comes later")
            loose = 0
            for item in exercise["items"]:
                unique(item["id"], "item")
                if len(item["targets"]) != len(item["answers"]):
                    errors.append(f"{tag}, {item['id']}: {len(item['answers'])} answer list(s) but {len(item['targets'])} target list(s)")
                for target in item["targets"]:
                    for cid in target:
                        if cid not in taught:
                            errors.append(f"{tag}, {item['id']}: unknown target {cid}")
                        elif taught[cid] > n:
                            errors.append(f"{tag}, {item['id']}: {cid} is taught later")
                    if target and target[0] in tracked:
                        tracked[target[0]] += 1
                loose += not any(item["targets"]) and not exercise.get("vocabulary")
                if exercise["type"] in ("classify", "matching"):
                    bank = exercise.get("word_bank", [])
                    for answer in (a for gap in item["answers"] for a in gap):
                        if answer not in bank:
                            errors.append(f"{tag}, {item['id']}: answer {answer!r} is not in the word bank")
            if loose:
                warnings.append(f"{tag}: {loose} item(s) practise no concept or word group of this file")
    few = sorted((count, cid) for cid, count in tracked.items() if count < FEW_ITEMS)
    if few:
        warnings.append(f"{len(few)} of {len(tracked)} tracked concepts have fewer than {FEW_ITEMS} gaps: " + ", ".join(f"{cid} ({count})" for count, cid in few))


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    path = Path(sys.argv[1])
    doc = json.loads(path.read_text(encoding="utf-8"))
    enhanced = "based_on" in doc
    name = "textbook-enhanced.schema.json" if enhanced else "textbook.schema.json"
    schema = json.loads((SCHEMAS / name).read_text(encoding="utf-8"))
    errors: list[str] = []
    warnings: list[str] = []
    validate(doc, schema, "$", schema, errors)
    stats = check_content(doc, errors)
    if enhanced and not errors:
        check_translations(doc, errors)
        stats["words"] = check_words(doc, errors)
        check_enhanced(doc, errors, warnings)
    print(f"{path}: " + ", ".join(f"{v} {k}" for k, v in stats.items()))
    for warning in warnings:
        print("WARN ", warning)
    for error in errors:
        print("ERROR", error)
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
