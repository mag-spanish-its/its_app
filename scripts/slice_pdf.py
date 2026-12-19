"""Slice a textbook PDF into one PDF per module, ready to upload to the Claude chat.

Slices follow the PDF outline (bookmarks): every level-2 entry under a chapter becomes one
slice; the chapter's opening pages go into its first slice. Front matter, appendices and
other non-chapter entries are skipped. File names carry the printed book page range, e.g.
``ch01-a_p001-021.pdf``. A ``slices.json`` manifest lists every slice with its title and
both page ranges (for the ``extraction`` block of the staging file).

See domain/README.md §8 and §9.

Usage (from the repo root):
    python scripts/slice_pdf.py --dry-run          # show the plan only
    python scripts/slice_pdf.py                    # write slices next to the PDF
    python scripts/slice_pdf.py --only ch01        # only chapter 1
    python scripts/slice_pdf.py "raw/Beginning Spanish/Beginning Spanish ¡Empecemos por aquí!.pdf"

Without a PDF argument, the script uses the only PDF under raw/ (slices excluded).
Requires PyMuPDF (scripts/requirements.txt).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

import pymupdf

REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "raw"


@dataclass
class Slice:
    name: str  # e.g. "ch01-a"
    chapter: str  # chapter title from the outline
    title: str  # module title from the outline
    pdf_pages: tuple[int, int]  # 1-based, inclusive
    book_pages: tuple[int, int]  # printed page numbers, inclusive

    @property
    def file_name(self) -> str:
        start, end = self.book_pages
        return f"{self.name}_p{start:03d}-{end:03d}.pdf"


def find_pdf(match: str | None) -> Path:
    """Return the only PDF under raw/ (optionally containing `match`), excluding slices."""
    candidates = [
        p for p in RAW_DIR.rglob("*.pdf")
        if "slices" not in p.parts and (match is None or match.lower() in p.name.lower())
    ]
    if len(candidates) != 1:
        listing = "\n  ".join(str(p.relative_to(REPO_ROOT)) for p in candidates) or "(none)"
        sys.exit(
            f"Expected exactly one PDF under raw/, found {len(candidates)}:\n  {listing}\n"
            "Pass the PDF path or --match <part of the file name>."
        )
    return candidates[0]


def module_slug(title: str) -> str:
    """'Module A: Our school' -> 'a'; 'Reflection and review' -> 'review'; else a short slug."""
    module = re.match(r"Module\s+([A-Z])\b", title)
    if module:
        return module.group(1).lower()
    if "review" in title.lower():
        return "review"
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug[:20].rstrip("-") or "part"


def book_page(doc: pymupdf.Document, pdf_page: int, offset: int | None) -> int:
    """Printed page number of a 1-based PDF page, from page labels or a fixed offset."""
    if offset is not None:
        return pdf_page - offset
    label = doc[pdf_page - 1].get_label()
    if not label.isdigit():
        sys.exit(
            f"PDF page {pdf_page} has no numeric page label ({label!r}); "
            "pass --page-offset (pdf_page = book_page + offset)."
        )
    return int(label)


def plan_slices(doc: pymupdf.Document, chapter_pattern: str, offset: int | None) -> list[Slice]:
    toc = doc.get_toc(simple=True)  # [level, title, page]
    if not toc:
        sys.exit("The PDF has no outline (bookmarks); cannot find chapters and modules.")
    chapter_re = re.compile(chapter_pattern)
    top_level = [(i, entry) for i, entry in enumerate(toc) if entry[0] == 1]

    slices: list[Slice] = []
    for n, (toc_index, (_, chapter_title, chapter_page)) in enumerate(top_level):
        match = chapter_re.match(chapter_title)
        if not match:
            continue  # front matter, appendix, glossary, ...
        chapter_id = f"ch{int(match.group(1)):02d}"
        next_top_page = top_level[n + 1][1][2] if n + 1 < len(top_level) else doc.page_count + 1
        children = []  # level-2 entries up to the next level-1 entry
        for entry in toc[toc_index + 1:]:
            if entry[0] == 1:
                break
            if entry[0] == 2:
                children.append(entry)
        if not children:
            children = [[2, chapter_title, chapter_page]]

        used: dict[str, int] = {}
        for k, (_, title, page) in enumerate(children):
            start = chapter_page if k == 0 else page  # chapter opener goes with the first module
            end = (children[k + 1][2] if k + 1 < len(children) else next_top_page) - 1
            slug = module_slug(title)
            used[slug] = used.get(slug, 0) + 1
            if used[slug] > 1:
                slug = f"{slug}{used[slug]}"
            slices.append(Slice(
                name=f"{chapter_id}-{slug}",
                chapter=chapter_title,
                title=title,
                pdf_pages=(start, end),
                book_pages=(book_page(doc, start, offset), book_page(doc, end, offset)),
            ))
    if not slices:
        sys.exit(f"No outline entry matched the chapter pattern {chapter_pattern!r}.")
    return slices


def write_slice(doc: pymupdf.Document, piece: Slice, out_dir: Path) -> Path:
    first, last = piece.pdf_pages
    part = pymupdf.open()
    part.insert_pdf(doc, from_page=first - 1, to_page=last - 1)
    # Show printed book page numbers in PDF viewers too.
    part.set_page_labels([{"startpage": 0, "prefix": "", "style": "D", "firstpagenum": piece.book_pages[0]}])
    title = doc.metadata.get("title") or "Source"
    part.set_metadata({
        "title": f"{title} — {piece.name} ({piece.title}), book pages {piece.book_pages[0]}–{piece.book_pages[1]}",
        "author": doc.metadata.get("author", ""),
    })
    target = out_dir / piece.file_name
    part.save(target, garbage=3, deflate=True)
    part.close()
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("pdf", nargs="?", type=Path, help="PDF to slice (default: the only PDF under raw/)")
    parser.add_argument("--match", help="pick the PDF under raw/ whose file name contains this text")
    parser.add_argument("--out", type=Path, help="output folder (default: slices/ next to the PDF)")
    parser.add_argument("--only", help="only slices whose name starts with this, e.g. ch01 or ch01-a")
    parser.add_argument("--chapter-pattern", default=r"^Chapter\s+(\d+)",
                        help="regex for chapter titles in the outline; group 1 = chapter number")
    parser.add_argument("--page-offset", type=int,
                        help="pdf_page = book_page + offset (default: read the PDF's page labels)")
    parser.add_argument("--dry-run", action="store_true", help="print the plan, write nothing")
    args = parser.parse_args()
    sys.stdout.reconfigure(errors="replace")  # titles contain ¡, í, ñ; never crash on a narrow console

    pdf_path = args.pdf if args.pdf else find_pdf(args.match)
    if not pdf_path.exists():
        sys.exit(f"Not found: {pdf_path}")
    doc = pymupdf.open(pdf_path)
    slices = plan_slices(doc, args.chapter_pattern, args.page_offset)
    if args.only:
        slices = [s for s in slices if s.name.startswith(args.only)]

    out_dir = args.out or pdf_path.parent / "slices"
    print(f"{pdf_path.name}: {doc.page_count} pages, {len(slices)} slices -> {out_dir}")
    for s in slices:
        count = s.pdf_pages[1] - s.pdf_pages[0] + 1
        print(f"  {s.file_name:<26} pdf {s.pdf_pages[0]:>3}-{s.pdf_pages[1]:<3} {count:>3} pages  {s.title}")
        if count > 100:
            print("    WARNING: over 100 pages; claude.ai will read it as text only")
    if args.dry_run:
        return

    out_dir.mkdir(parents=True, exist_ok=True)
    for s in slices:
        write_slice(doc, s, out_dir)
    manifest = {
        "source_pdf": pdf_path.name,
        "slices": [
            {**asdict(s), "file": s.file_name,
             "pdf_pages": list(s.pdf_pages), "book_pages": list(s.book_pages)}
            for s in slices
        ],
    }
    (out_dir / "slices.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(slices)} slices and slices.json")


if __name__ == "__main__":
    main()
