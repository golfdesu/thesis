---
name: latex-porter
description: >-
  Use this skill to convert Markdown thesis chapters and manuscripts into publication-ready LaTeX documents
  (IEEEtran / Elsevier / University Thesis format), mapping Wikilinks to BibTeX citations, formatting equations, and verifying compilation.
---

# Markdown to LaTeX & Overleaf Porter Skill (`/latex-porter`)

This skill automates the translation of Markdown-authored thesis chapters, research synthesis notes, and journal drafts from the Obsidian vault into clean, publication-ready LaTeX source code compatible with Overleaf and standard TeX distributions.

---

## 🎯 Primary Use Cases

1. **Chapter-by-Chapter Thesis Export:** Convert Markdown chapters (`Chapter 1` through `Chapter 5`) into standalone `.tex` files or an assembled master document (`main.tex`).
2. **Journal Manuscript Compilation:** Convert draft articles into `IEEEtran` (two-column) or Elsevier `cas-dc` format.
3. **Wikilink to Citation Resolution:** Map Obsidian `[[2023_PatchTST_A_Time_Series_is_Worth_64_Words]]` or `[[nie2023patchtst]]` directly into proper `\cite{nie2023patchtst}` keys from `thesis_references.bib`.
4. **Math, Table, and Cross-Reference Conversion:** Convert Markdown tables to `booktabs`, map display equations to `\begin{equation}...\end{equation}`, and replace figure/table links with `\label{}` and `\ref{}`.

---

## 🛠️ Translation & Formatting Rules

| Markdown Feature | LaTeX Target Environment / Command |
|---|---|
| `[[Paper_Note]]` | `\cite{authorYYYYkeyword}` (verified against `thesis_references.bib`) |
| `$$... \tag{N}$$` | `\begin{equation}\label{eq:N} ... \end{equation}` |
| Callout `> [!NOTE]` | `\begin{tcolorbox}[title=...] ... \end{tcolorbox}` or italicized remark |
| Markdown Tables | `\begin{table}\begin{tabular} ... \end{tabular}\end{table}` with `\toprule`, `\midrule`, `\bottomrule` |
| `![[figure.png]]` | `\begin{figure}\includegraphics[width=\linewidth]{figures/figure.png}\caption{...}\label{fig:...}\end{figure}` |
| Headers `#` / `##` / `###` | `\section{...}`, `\subsection{...}`, `\subsubsection{...}` |

---

## 📋 Execution Workflow

### Step 1: Ingest Source Markdown
Read target Markdown file from vault (e.g. manuscript draft or chapter note).

### Step 2: Extract & Map Citations
1. Scan for all `[[...]]` wikilinks that refer to papers.
2. Cross-reference with `thesis_references.bib` to retrieve the canonical citation key.
3. Replace with `\cite{canonical_key}`. Warn if a wikilink target has no entry in `.bib`.

### Step 3: Convert Structural Elements
- Convert headings to LaTeX sectioning hierarchy.
- Convert Markdown bullet lists to `itemize` or `enumerate`.
- Convert tabular blocks into proper LaTeX `tabular` with column alignments (`l`, `c`, `r`).
- Preserve math formulas, ensuring special characters (`_`, `%`, `&`, `#`) inside regular text are properly escaped as `\_`, `\%`, `\&`, `\#`.

### Step 4: Pre-Flight Syntax Audit
Verify:
1. No unescaped special characters in text blocks.
2. Balanced curly braces `{}` and equation environments.
3. All `\cite{}` keys exist in `thesis_references.bib`.
4. All `\ref{}` have corresponding `\label{}` definitions.

### Step 5: Output Artifact
Save the converted file to `exports/latex/<filename>.tex` and produce an Overleaf bundle checklist (TeX source, `.bib` file, and `figures/` directory).
