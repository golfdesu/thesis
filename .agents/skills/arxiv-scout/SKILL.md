---
name: arxiv-scout
description: >-
  Use this skill to discover, filter, and pre-screen recent research papers from arXiv and academic APIs,
  perform automated 3-place duplicate checks against the vault, and stage candidate PDFs into raw_sources/New/ for ingestion.
---

# arXiv Literature Scout Skill (`/arxiv-scout`)

This skill defines the protocol for automated literature discovery, tracking new developments (especially 2025-2026 preprints in EV load forecasting, Time Series Foundation Models, and Mamba/SSMs), screening them against the vault, and staging PDFs for `/ingest-paper`.

---

## 🎯 Primary Use Cases

1. **Targeted arXiv Scouting:** Search arXiv for specific query terms (e.g., `"EV charging load forecasting"`, `"spatio-temporal mamba"`, `"conformal prediction EV"`, `"time series foundation model"`).
2. **Weekly / Monthly Domain Horizon Scanning:** Monitor core categories (`cs.LG`, `stat.ML`, `eess.SY`, `math.ST`) for breakthrough architectures relevant to the 8 research pillars in `research_gaps.md`.
3. **Automated 3-Place Duplicate Check:** Ensure proposed papers do not already exist in `raw_sources/*.pdf`, `wiki/papers/*.md`, or `scratch/txt/*.txt` under different filenames or arXiv IDs.
4. **Staging & Canonical Naming:** Download the PDF, verify title and publication year, format the canonical name `YYYY_Keywords.pdf`, and stage the file in `raw_sources/New/` ready for `/ingest-paper`.

---

## 🛠️ Query & Retrieval Protocol

### 1. arXiv API Query Endpoint
Use Python `urllib` to query the public arXiv API:
`http://export.arxiv.org/api/query?search_query=all:<QUERY>&start=0&max_results=10&sortBy=submittedDate&sortOrder=descending`

### 2. Candidate Filtering Heuristics
A paper qualifies for staging if it satisfies **at least two** of the following:
- Focuses directly on EV charging load, station occupancy, or power system demand forecasting.
- Introduces or benchmarks a state-of-the-art time-series architecture (Mamba/SSM, Transformer, Diffusion, Foundation Model) evaluated on high-frequency temporal data.
- Addresses peak-load underestimation, quantile crossing, spatio-temporal dynamics, or data scarcity.
- Provides public datasets, code repositories, or open benchmarks.

---

## 📋 Execution Workflow

### Step 1: Execute Query
Run a python search script or curl command against arXiv:
```python
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

query = "EV charging load forecasting"
url = f"http://export.arxiv.org/api/query?search_query=all:{urllib.parse.quote(query)}&start=0&max_results=5&sortBy=submittedDate&sortOrder=descending"

req = urllib.request.Request(url, headers={"User-Agent": "Thesis-Agent/1.0"})
with urllib.request.urlopen(req) as resp:
  root = ET.fromstring(resp.read())
# Parse entry title, published date, pdf link, and abstract
```

### Step 2: Mandatory 3-Place Duplicate Check
Before downloading any PDF, perform the 3 checks defined in `AGENTS.md` (Step 0b):
1. **Basename / arXiv ID Check:** Compare arXiv ID (e.g. `2403.12345`) against existing files in `raw_sources/`.
2. **Paper Note Check:** Search `wiki/papers/` for matching author/keyword patterns.
3. **Title / DOI Match:** Compare normalized paper title against `index.md` and `paper_digest.md`.
If matched: skip paper and report that it is already ingested.

### Step 3: Canonical Renaming & Staging
For accepted candidates:
1. Extract publication year (`YYYY`) and primary author/concept.
2. Format filename: `YYYY_Author_Keywords.pdf` (e.g. `2026_Zhang_Mamba_EV_Forecasting.pdf`).
3. Download PDF to `raw_sources/New/YYYY_Author_Keywords.pdf`.
4. Output a candidate summary card with Title, Authors, arXiv Link, Abstract Excerpt, and Suggested Wikilink.

### Step 4: Next Action Handoff
Notify the researcher that the PDF has been staged in `raw_sources/New/` and offer to run `/ingest-paper` immediately.
