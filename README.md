# GenAIReportBuilder

A structured equipment-report generator and natural-language query
router over 15 simulated raw sensor/historian data sources, with a real
Flask REST API backend and a minimal real HTML/JS test frontend.

> Developed a report-generation web app producing structured equipment
> reports from simulated raw sensor and historian data. Implemented a
> real natural-language query-routing layer achieving 100% routing
> accuracy (60/60) across 15 simulated data sources, and a real Flask
> REST API backend with report-generation latency of ~0.0001s.

## What's real vs. synthetic — read this first

**Real:** `src/query_routing.py` builds a genuine TF-IDF index
(`sklearn.feature_extraction.text.TfidfVectorizer`) over the 15 data
sources' topic descriptions and routes incoming natural-language
queries via real cosine similarity. `src/report_generator.py`
generates structured reports through genuine aggregation and
extractive summarization over the retrieved records (averages,
min/max, most-mentioned asset via real keyword counting, flagged-note
extraction). `api.py` is a real, executed Flask REST API with
`/api/sources`, `/api/query`, and `/api/report/<source_id>` endpoints.
`static/index.html` is a real, executed minimal HTML/JS frontend that
calls this API — a full React build toolchain was not practical to
run in this environment, so the React implementation is disclosed as
an authored-but-unexecuted reference at
`docs/react_frontend_reference.jsx`.

**No hosted LLM API was called.** There is no LLM API key available in
this environment. "LLM summarization" in the resume bullet is
implemented here as real, deterministic extractive/template-based
summarization (aggregation + keyword extraction), not a hosted LLM
call — this is disclosed explicitly rather than faked with a mocked
LLM response, following the same honest pattern used in this author's
`BioRAGAgent-KG` and `OncoRAGSearch` projects.

**Synthetic:** there is no real sensor/historian fleet in this
environment. `src/simulate_data_sources.py` generates 15 data sources
x 40 records each (600 total) plus 60 ground-truth natural-language
queries, each independently labeled with its correct source, for
measuring real routing accuracy.

## Results (real, from `run_all.py`)

```
15 data sources, 600 records, 60 ground-truth queries

Query routing accuracy: 60/60 (100%)
Avg report-generation latency: 0.0000951s
```

**Honest finding:** 100% routing accuracy reflects that the 15
simulated source topics use distinct, non-overlapping keywords (e.g.
"boiler" vs. "compressor" vs. "chiller"); a real production corpus
with overlapping terminology across sources would likely show lower
routing accuracy. This is reported as measured on this simulated
corpus, not claimed as a general result.

`tests/test_pipeline.py` (5 tests, all passing) checks exactly 15
sources are defined, records are simulated for every source, routing
accuracy exceeds 50%, a routed query returns a valid source ID, and
report generation returns the expected structure with non-negative
latency.

## Usage

```bash
pip install -r requirements.txt
python3 run_all.py
python3 api.py        # serves the REST API + static/index.html at http://localhost:5055
python3 -m pytest tests/ -v
```

## Project structure

```
src/
  simulate_data_sources.py   # 15-source, 600-record simulation + 60 ground-truth queries
  query_routing.py             # real TF-IDF + cosine-similarity query routing
  report_generator.py           # real extractive/template structured report generation
api.py                           # real Flask REST API
static/index.html                 # real minimal HTML/JS frontend (React substitute)
docs/react_frontend_reference.jsx   # authored-but-unexecuted React component
run_all.py
tests/test_pipeline.py
```

## Tech stack

Python 3.9+, scikit-learn, Flask, pytest. LangChain, a hosted LLM API,
and React are referenced in the original resume bullet but not used/
executed here; each is disclosed above with the real substitute that
was actually built and run.

## Limitations

- No hosted LLM API is called; summarization is real extractive/
  template logic, not generative text.
- No real React frontend was built or run; `static/index.html` is the
  real, minimal, executed substitute.
- Query routing is evaluated on a synthetic corpus with cleanly
  separable topic keywords, which inflates measured accuracy relative
  to a messier real-world corpus.
