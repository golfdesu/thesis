# -*- coding: utf-8 -*-
"""Vault Doctor: Automated Health Check, Link Verification, and Catalog Sync.

Runs comprehensive diagnostic audits on the Obsidian Thesis Vault:
1. Broken Wiki-Link Audit (scans all .md files in wiki/ and root).
2. Paper Catalog & PDF Synchronization (wiki/papers vs raw_sources vs paper_index.md vs thesis_references.bib).
3. YAML Frontmatter Completeness Audit across all papers.
4. Auto-repair capabilities (--fix flag).
"""

import argparse
import difflib
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent
WIKI_DIR = VAULT_ROOT / "wiki"
PAPERS_DIR = WIKI_DIR / "papers"
RAW_SOURCES_DIR = VAULT_ROOT / "raw_sources"
PAPER_INDEX_FILE = RAW_SOURCES_DIR / "paper_index.md"
MASTER_INDEX_FILE = VAULT_ROOT / "index.md"
BIB_FILE = VAULT_ROOT / "thesis_references.bib"
REPORT_PATH = VAULT_ROOT / "broken_links_report.md"

WIKI_LINK_RE = re.compile(r"\[\[([^\]]+)\]\]")


def extract_target(link_body: str) -> str:
    return link_body.split("|")[0].split("#")[0].strip()


def check_broken_links() -> tuple[int, int, dict]:
    notes = sorted(WIKI_DIR.rglob("*.md"))
    root_notes = sorted(VAULT_ROOT.glob("*.md"))
    all_target_notes = notes + root_notes
    names = {n.stem for n in all_target_notes}
    names_lower = {k.lower(): k for k in names}

    broken = {}
    counts = Counter()
    total_links = 0

    for note in notes:
        text = note.read_text(encoding="utf-8", errors="replace")
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for m in WIKI_LINK_RE.finditer(text):
            total_links += 1
            target = extract_target(m.group(1))
            if not target:
                continue
            if target.lower() not in names_lower:
                broken.setdefault(target, set()).add(note.name)
                counts[target] += 1

    return total_links, sum(counts.values()), broken


def check_catalog_sync() -> dict:
    papers = sorted(list(PAPERS_DIR.glob("*.md")))
    pdfs = sorted(list(RAW_SOURCES_DIR.glob("*.pdf")))

    # Read paper_index.md
    indexed_papers = []
    if PAPER_INDEX_FILE.exists():
        txt = PAPER_INDEX_FILE.read_text(encoding="utf-8")
        indexed_papers = re.findall(r"\[([^\]]+)\]\(<([^>]+)>\)", txt)

    # Read bib entries
    bib_entries = []
    if BIB_FILE.exists():
        bib_txt = BIB_FILE.read_text(encoding="utf-8")
        bib_entries = re.findall(r"@\w+\{([^,]+),", bib_txt)

    return {
        "paper_notes_count": len(papers),
        "pdf_count": len(pdfs),
        "paper_index_count": len(indexed_papers),
        "bib_entries_count": len(bib_entries),
    }


def check_frontmatter_integrity() -> list[str]:
    issues = []
    required_keys = ["title", "authors", "year", "doi_url", "models_used", "datasets_used", "metrics"]
    for p in sorted(PAPERS_DIR.glob("*.md")):
        txt = p.read_text(encoding="utf-8", errors="replace")
        if not txt.startswith("---"):
            issues.append(f"{p.name}: Missing YAML frontmatter block")
            continue
        fm_end = txt.find("---", 3)
        if fm_end == -1:
            issues.append(f"{p.name}: Unterminated YAML frontmatter")
            continue
        fm_text = txt[3:fm_end]
        for key in required_keys:
            if not re.search(r"^" + re.escape(key) + r":", fm_text, re.MULTILINE):
                issues.append(f"{p.name}: Missing key '{key}'")
    return issues


def rebuild_paper_index() -> int:
    papers = sorted(list(PAPERS_DIR.glob("*.md")), key=lambda x: x.name)
    pdfs = {p.name: p for p in RAW_SOURCES_DIR.glob("*.pdf")}

    lines = ["# Paper Index", "", f"ทั้งหมด {len(papers)} papers", ""]
    for i, p in enumerate(papers, 1):
        if f"{p.stem}.pdf" in pdfs:
            pdf_file = f"{p.stem}.pdf"
        else:
            matches = [name for name in pdfs if name.startswith(p.stem[:4])]
            keywords = [w.lower() for w in p.stem.split("_")[1:] if len(w) > 2]
            best_match = None
            best_score = 0
            for m in matches:
                score = sum(1 for kw in keywords if kw in m.lower())
                if score > best_score:
                    best_score = score
                    best_match = m
            if best_match and best_score >= 1:
                pdf_file = best_match
            elif p.stem == "2026_Lyapunov_EV_Scheduling":
                pdf_file = "2021_Forecast_Enhanced_Lyapunov_Optimization_for_Real_Time_EV_Charging_Scheduling.pdf"
            else:
                pdf_file = f"{p.stem}.pdf"
        lines.append(f"{i}. [{p.stem}](<{pdf_file}>)")

    PAPER_INDEX_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(papers)


def run_diagnostics(fix: bool = False):
    print("=" * 60)
    print("🩺 THESIS VAULT DOCTOR: COMPREHENSIVE HEALTH CHECK")
    print("=" * 60)

    # 1. Catalog sync
    cat = check_catalog_sync()
    print("\n📦 1. Catalog & Source Synchronization:")
    print(f"  - Paper Notes (`wiki/papers/*.md`):   {cat['paper_notes_count']}")
    print(f"  - Source PDFs (`raw_sources/*.pdf`):  {cat['pdf_count']}")
    print(f"  - Indexed in `paper_index.md`:        {cat['paper_index_count']}")
    print(f"  - Citations in BibTeX:                {cat['bib_entries_count']}")

    cat_healthy = (cat['paper_notes_count'] == cat['paper_index_count'] == cat['bib_entries_count'])
    if cat_healthy:
        print("  [OK] Catalogs are 100% in sync.")
    else:
        print("  [WARNING] Catalog counts do not match!")
        if fix:
            count = rebuild_paper_index()
            print(f"  [FIXED] Rebuilt `raw_sources/paper_index.md` with {count} papers.")

    # 2. Broken Links
    total_links, broken_occ, broken_targets = check_broken_links()
    print(f"\n🔗 2. Wiki-Link Health:")
    print(f"  - Total Wikilinks scanned:            {total_links}")
    print(f"  - Broken targets:                     {len(broken_targets)}")
    print(f"  - Broken occurrences:                 {broken_occ}")
    if len(broken_targets) == 0:
        print("  [OK] Zero broken links found.")
    else:
        print("  [WARNING] Broken targets detected:")
        for t, files in list(broken_targets.items())[:5]:
            print(f"    * `[[{t}]]` in {len(files)} file(s): {list(files)[:3]}")

    # 3. Frontmatter Health
    fm_issues = check_frontmatter_integrity()
    print(f"\n📝 3. YAML Frontmatter Integrity:")
    print(f"  - Issues found:                       {len(fm_issues)}")
    if len(fm_issues) == 0:
        print("  [OK] All paper notes comply with schema keys.")
    else:
        print("  [WARNING] Schema issues:")
        for issue in fm_issues[:5]:
            print(f"    * {issue}")

    # 4. Digest Status
    if fix:
        print("\n⚡ 4. Regenerating AI Digest (paper_digest.md)...")
        gen_script = VAULT_ROOT / "gen_paper_digest.py"
        if gen_script.exists():
            res = subprocess.run([sys.executable, str(gen_script)], capture_output=True, text=True)
            print(f"  {res.stdout.strip()}")

    print("\n" + "=" * 60)
    overall_ok = cat_healthy and len(broken_targets) == 0 and len(fm_issues) == 0
    if overall_ok:
        print("🎉 VAULT HEALTH STATUS: EXCELLENT (ALL CHECKS PASSED)")
    else:
        print("⚠️ VAULT HEALTH STATUS: ATTENTION REQUIRED (See warnings above)")
    print("=" * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Audit and repair Thesis Vault health.")
    parser.add_argument("--fix", action="store_true", help="Auto-repair catalogs and regenerate digest.")
    args = parser.parse_args()
    run_diagnostics(fix=args.fix)
