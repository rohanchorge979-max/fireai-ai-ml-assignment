# Project B — Results and evidence status

## Dataset

Source: NYC Open Data 311 Service Requests, Socrata dataset `erm2-nwe9`, filtered by `created_date` in calendar year 2023. Download with `python -m project_b.data_loader`; the loader paginates the API. Profile with `python -m project_b.profile`. Output is saved to `data/nyc311_2023.csv` and `project_b/nyc311_2023_profile.json`.

**This environment did not successfully download the live source data (network/DNS unavailable).** Consequently no real-data counts, examples or quality findings are claimed here. Run the commands in an internet-connected environment and commit the generated profile plus a documented data snapshot or reproducible download instructions.

## Controlled synthetic evaluation

`python -m project_b.evaluate` runs a seeded synthetic fixture through 12 corruption injectors and rule/statistical detectors. Results are saved in `synthetic_evaluation.json`. These metrics describe only that synthetic fixture, not NYC 311 production data. The initial synthetic run revealed blind spots, including renamed-column and near-duplicate detection; do not describe the detector suite as perfect.

## Detector families

- Rules/schema: missing columns, invalid date order, coordinate bounds, nulls, obvious date formats, sentinel ZIP values, contradictions, PII patterns and duplicates.
- Statistical/ML: IsolationForest on numeric fields and batch null-rate checks. This is an anomaly signal, not a semantic truth detector.
- Gemini: optional redacted sample review through `llm_adapter.py`; requires `GEMINI_API_KEY`. LLM results are advisory and not run by the default test command.
- Hybrid: combines deterministic rule and statistical alerts; Gemini review should be applied only to selected flagged/sampled records after privacy review.

## Metrics and cost

The synthetic JSON contains confusion-matrix counts, precision, recall, false-positive rate and measured local elapsed time for the combined rule/statistical detector. It does not yet contain per-detector per-problem comparisons, a clean-batch false-alarm benchmark, live Gemini cost, or a representative laptop throughput benchmark. Cost per million rows must be calculated from observed API usage and actual pricing; do not infer it from synthetic timings.

## Required before claiming completion

- Download and profile the actual full 2023 source; preserve counts and representative examples.
- Run clean batches and corrupted batches with row-level ground truth.
- Report rule, statistical/ML, Gemini and hybrid results separately for every corruption type.
- Measure live Gemini latency/tokens and cost using current billing data.
- Benchmark on a named laptop/CPU/RAM and record software versions.
- Scale estimates for 50 million rows/day and 120 customers must state assumptions and be labelled projections.
