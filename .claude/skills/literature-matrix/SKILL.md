---
name: literature-matrix
description: >-
  Use this skill to extract, filter, and construct multi-dimensional literature comparison matrices
  and benchmark tables across the 118 papers in the Thesis vault for Chapter 2 literature reviews,
  journal related-work sections, and comprehensive gap analyses.
---

# Literature Comparison Matrix Skill (`/literature-matrix`)

This skill extracts structured technical attributes from the 118-paper research corpus (`wiki/papers/` and `paper_digest.md`) to build publication-grade comparative taxonomy tables and literature matrices.

---

## 🎯 Primary Use Cases

1. **Thesis Chapter 2 Literature Tables:** Systematic comparison matrices grouping papers by methodology, resolution, forecasting horizon, or dataset.
2. **Journal Related Work Sections:** High-density summary tables comparing state-of-the-art EV load forecasting architectures against proposed models.
3. **Targeted Sub-Domain Surveys:**
   - Spatial-Temporal Graph Neural Networks vs Pure Attention.
   - Deterministic Point Forecasting vs Probabilistic Uncertainty Quantification (Conformal Prediction, Quantile Regression, Diffusion).
   - Pointwise vs Patch-based vs Inverted Variate Tokenization.
   - Next-Generation Sequence Models (Mamba/SSMs, KANs, Foundation Models) in Power Systems.

---

## 🛠️ Data Sources & Retrieval Pipeline

1. **Fast Filtering (Tier 1):** Scan `paper_digest.md` or invoke `scripts/hierarchical_query_engine.py` to identify papers matching the target topic, model family, or dataset.
2. **Deep Attribute Extraction (Tier 2):** Read the frontmatter and `## 📊 Dataset & Input Features`, `## 🧠 Methodology & Model Architecture`, and `## 📈 Performance & Results` of the matched notes in `wiki/papers/`.
3. **Gap Alignment:** Cross-reference extracted limitations with the 8 taxonomy pillars in `research_gaps.md`.

---

## 📊 Standard Matrix Schema

When assembling literature tables, adhere to this standard 8-column comparative format:

| Paper & Year | Model Architecture | Input Lookback ($L$) & Horizon ($H$) | Datasets & Resolution | External Covariates (Weather/Price/Traffic) | Evaluation Metrics | Key Empirical Result | Primary Limitation / Gap |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `[[Paper_Note]]` | Architecture details | $L=96, H=48$ (15-min) | Dataset name & size | Weather, TOU tariff | MAE, RMSE, WAPE | Concrete numerical findings | Specific open gap (`[[research_gaps]]`) |

---

## 📋 Execution Workflow

### Step 1: Parse the Comparison Query
Identify the scope and filtering criteria:
- **By Architecture Family:** e.g., "Compare all Transformer and Mamba papers in the vault."
- **By Dataset:** e.g., "List all papers evaluated on Caltech ACN or ElaadNL."
- **By Forecasting Objective:** e.g., "Extract all probabilistic forecasting papers and compare their coverage guarantee methods."
- **By Operational Horizon:** e.g., "Compare ultra-short-term (minute-level) vs day-ahead (48-step) models."

### Step 2: Extract Verified Facts
- Extract exact values from notes. Never estimate or hallucinate lookback lengths, horizons, or metrics.
- If an attribute was not reported in the original paper, explicitly state `Not specified in paper`.
- Ensure every paper title uses strict Obsidian Wikilink format: `[[YYYY_Author_Title]]`.

### Step 3: Format the Output Table & Narrative Synthesis
- Render the Markdown table cleanly.
- Follow the table with a 3-part synthesis narrative:
  1. **Methodological Evolution:** How architectures evolved from RNN/LSTM baselines to Spatial-Temporal Graphs, Transformers, and SSMs.
  2. **Pareto Trade-offs:** The trade-offs between computational overhead (parameter count, inference time) and peak forecasting accuracy.
  3. **Identified White Space:** Explicitly highlight what combination has NOT yet been attempted in the literature, pointing directly to the thesis contribution.
