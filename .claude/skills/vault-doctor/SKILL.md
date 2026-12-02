---
name: vault-doctor
description: >-
  Use this skill to audit, diagnose, and auto-repair the health of the Thesis Obsidian Vault,
  checking broken wiki-links, catalog and PDF synchronization, YAML frontmatter integrity,
  and regenerating the one-file AI digest.
---

# Vault Doctor Skill (`/vault-doctor`)

This skill acts as an automated diagnostic and maintenance protocol for the entire Thesis research vault, ensuring 100% graph integrity, catalog synchronization, and schema adherence.

---

## 🎯 Primary Use Cases

1. **Broken Link Detection & Resolution:** Scans all 1,190+ notes to find unresolved `[[wikilinks]]` and identify suggestions or canonical note renames.
2. **Catalog & Citation Synchronization:** Ensures that `wiki/papers/*.md` (118 notes), `raw_sources/*.pdf` (119 PDFs), `raw_sources/paper_index.md`, `index.md`, and `thesis_references.bib` have exact 1-to-1 parity.
3. **YAML Frontmatter Integrity Check:** Scans all paper summaries to confirm they contain mandatory YAML keys (`title`, `authors`, `year`, `doi_url`, `models_used`, `datasets_used`, `metrics`) and valid formatting.
4. **Deep BibTeX & Citation Integrity Audit (`/vault-doctor bibtex`):**
   - **Ghost Citations:** Scans manuscript drafts and chapter notes for `\cite{key}` that do not exist in `thesis_references.bib`.
   - **Orphan Citations:** Detects `.bib` entries never referenced in the vault.
   - **Metadata & Style Linter:** Audits missing DOIs, volume, pages, year, author separators (`and`), and uppercase bracing `{{EV}}` / `{{LSTM}}` to prevent BibTeX lowercasing.
5. **Automated Repair & AI Digest Regeneration:** Automatically rebuilds out-of-sync catalogs and reruns `gen_paper_digest.py` to keep `paper_digest.md` up to date.

---

## 🛠️ Automated Diagnostic Script

This skill is powered by the automated Python engine at `scripts/vault_doctor.py`:

```bash
# Run read-only health check:
python scripts/vault_doctor.py

# Run health check with auto-repair (rebuild catalogs & regenerate AI digest):
python scripts/vault_doctor.py --fix
```

---

## 📋 Execution Workflow

### Step 1: Run Full Vault Diagnostic
Execute `python scripts/vault_doctor.py` via PowerShell/Bash to inspect:
1. Catalog parity (paper notes vs PDF count vs bib count vs paper_index entries).
2. Wiki-link graph resolution (broken target count and broken occurrences).
3. YAML frontmatter completeness.

### Step 2: Analyze Diagnostic Report
- If **Broken Targets > 0**: Inspect `broken_links_report.md` to see which notes contain broken targets. Apply the canonical alias mapping or unwrap external citations into plain text.
- If **Catalog Desync detected**: Check which paper was newly added or renamed without updating `raw_sources/paper_index.md` or `thesis_references.bib`.
- If **YAML Issues detected**: Inspect the offending note in `wiki/papers/` and add missing metadata keys.

### Step 3: Execute Auto-Repair Protocol
When instructed or when desync is found, execute:
1. `python scripts/vault_doctor.py --fix` (rebuilds `paper_index.md` and regenerates `paper_digest.md`).
2. `python scripts/report_broken_links.py` to verify broken targets reach 0.

### Step 4: Record Maintenance Log
Append a maintenance entry to `log.md` with:
- Date of audit.
- Total notes scanned, total links checked, and broken targets resolved.
- Confirmation of catalog synchronization.
