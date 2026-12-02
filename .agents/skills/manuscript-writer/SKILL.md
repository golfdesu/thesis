---
name: manuscript-writer
description: >-
  Use this skill to draft, structure, and refine Q1-grade journal manuscripts (IEEE TSG, Applied Energy,
  Energy and AI) and Master's thesis chapters (Chapters 1 to 5) for EV charging load forecasting,
  synthesizing the 122-paper corpus, 32-model empirical benchmark, and Model 00 engineering formulation.
---

# Manuscript & Thesis Chapter Writer Skill (`/manuscript-writer`)

This skill defines the end-to-end workflow for authoring publication-ready academic papers and thesis chapters from the accumulated knowledge graph, empirical benchmarks, and architectural proposals in this vault.

---

## 🎯 Primary Use Cases

1. **Journal Manuscript Drafting:** Full papers or targeted sections (Abstract, Introduction, Related Work, Methodology, Benchmark Evaluation, Engineering Discussion, Conclusion) targeted at Q1 venues (*IEEE Transactions on Smart Grid*, *Applied Energy*, *Energy and AI*, *Electric Power Systems Research*).
2. **Master's Thesis 5-Chapter Drafting:**
   - **Chapter 1:** Introduction, Background, Physical Grid Motivation, Research Objectives, Scope, and Contributions.
   - **Chapter 2:** Comprehensive Literature Review & Gap Analysis (synthesizing the 122-paper corpus across 8 research pillars).
   - **Chapter 3:** Proposed Methodology (Model 00: Inverted Variate Tokenization, EEO Subspace Disentanglement, and Tri-Objective Orthogonal Regularization).
   - **Chapter 4:** Rigorous Empirical Benchmark & Comparative Evaluation (32 models across 10 deterministic seeds on NVIDIA H100; Caltech & JPL datasets).
   - **Chapter 5:** Engineering Implications for Smart Grids, EMS/SCADA Integration, Limitations, and Future Directions.

---

## 🛠️ Mandatory Grounding Sources

Every claim, baseline comparison, and citation must be grounded strictly in the local vault and canonical benchmark repository:

1. **Experimental Ground Truth (`C:\Users\chaya\Documents\Program\Practice\model` + Vault Synthesis):**
   - **Canonical Code & Raw Results (`C:\Users\chaya\Documents\Program\Practice\model`)** — Primary empirical source of truth: `docs/benchmark_summary.md`, `docs/benchmark_summary.tex`, `outputs/benchmark_summary.csv`, `ablation_summary.md`, `00_tfm_custom_pytorch*.json`, and `plots/` (10 deterministic seeds across 32 models).
   - `proposed_architectures.md` — Complete formulation and 10-seed performance synthesis of Model 00 vs 32 benchmark architectures.
   - `fast_track_thesis_strategy.md` — Empirical highlights (RMSE, R2, Peak WAPE, Seed Std, Win Rate, Training Speed).
   - `electrical_engineering_strategy.md` — Power systems framing (transformer thermal protection, spinning reserves, dispatch horizons).
2. **Literature & Citations (Obsidian Thesis Vault):**
   - `paper_digest.md` — Verified one-file digest of all 122 papers.
   - `research_gaps.md` — 559 extracted gaps across 8 taxonomy pillars (122 papers).
   - `thesis_references.bib` — Master BibTeX bibliography (122 verified entries).

---

## 📋 Execution Workflow

### Step 1: Determine Target Scope & Venue Architecture
- Clarify target artifact:
  - Journal Paper (e.g. *IEEE Transactions on Smart Grid* two-column format or *Applied Energy* format).
  - Specific Thesis Chapter (Chapter 1, 2, 3, 4, or 5).
- Identify target audience: Power Systems Engineers and Smart Grid Operators vs AI/ML specialists.

### Step 2: Mechanistic Engineering Framing (The "Never Incremental" Rule)
Never frame the contribution as merely "applying an existing algorithm to a new dataset." Always structure the narrative through power systems physics and representation geometry:
1. **The Physical Problem:** EV charging load is highly bursty and sparse (long inactive periods punctuated by sudden high-power charging spikes).
2. **The Failure Mode:** In standard multi-head attention, bursty data causes **Attention Rank Collapse and Head Redundancy** (heads collapse into identical attention subspaces, condition number blows up, and the model oversmooths peak demand).
3. **The Solution Mechanism:**
   - Inverted variate tokenization eliminates zero-placeholder decoder failures.
   - Dual-stream projections disentangle endogenous demand momentum from exogenous meteorological physics.
   - Tri-objective orthogonal regularization forces head diversity and conditions the weight manifold, preventing oversmoothing and reducing peak WAPE by protecting physical distribution transformers from overload.

### Step 3: Precise Citation & Baseline Attribution
- Use actual BibTeX keys from `thesis_references.bib` (e.g., `\cite{zhou2021informer}`, `\cite{liu2024itransformer}`, `\cite{nie2023patchtst}`).
- When referencing vault notes in Markdown, use Wikilinks: `[[2021_Informer_Beyond_Efficient_Transformer]]`, `[[2024_iTransformer_Inverted_Transformers_Effective_Time_Series]]`.
- Never cite external papers with Wikilinks if they are not in `wiki/papers/`.

### Step 4: Mathematical Rigor
- Render all equations in clean, numbered LaTeX blocks (`$$... \tag{N}$$`).
- Explicitly define every symbol, dimension, tensor shape, and loss weight.
- Include architectural diagrams (ASCII or Mermaid) depicting sequence flow and tensor transformations.

### Step 5: Empirical Precision (No Hand-Waving)
- State exact metrics with confidence bounds: `7.8289 \pm 0.1022` kW RMSE, `0.6801 \pm 0.0084` R2 score, Peak WAPE `27.14%`.
- Compare against nearest competitive baselines across model families (LightGBM, ModernTCN, Crossformer, iTransformer, PatchTST, DLinear).
- Quantify engineering value: e.g., 36.5% variance reduction across seeds, 22.5% faster convergence, and 21.5% reduction in systematic overestimation bias for JPL workplace charging.
