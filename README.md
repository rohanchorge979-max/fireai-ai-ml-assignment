# FireAI AI/ML Engineer Take-Home Assignment

Two reproducible Python workstreams: (A) Indian salary-tax approach comparison and (B) NYC 311 data-quality corruption/detection.

## Status – read before submission

This repository is an engineering implementation and reproducible test scaffold. It is **not yet a fully validated final assignment**. In particular, at least 30 official Income Tax Department calculator comparisons and profiling/evaluation on the actual NYC 311 2023 dataset remain to be completed. Gemini benchmarks also require a configured API key. No unmeasured results are claimed.

## Setup

Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Android: use a cloud Python environment such as GitHub Codespaces (browser) if available
pip install -r requirements.txt
python run_all.py
```

`python run_all.py` regenerates 200 salary scenarios and 50 natural-language examples, runs pytest, local Project A execution checks, synthetic Project B evaluation and a demo. A successful run verifies code execution, **not tax-law accuracy or real-world detection performance**.

## Project A

- Deterministic salary-tax engine for two financial years and two regimes.
- Conservative salary parser that asks clarification for ambiguous inputs.
- Optional Gemini query-time adapter.
- Validated declarative rule document executor; does not run generated Python source.
- Generated case files: `project_a/test_cases_200.csv`, `project_a/natural_language_50.csv`.
- Run `python -m project_a.evaluate`.

Scope limitations and pending validations are documented in `RESULTS_A.md`.

## Project B

- 12-category synthetic corruption injector with labels.
- Rule-based and IsolationForest-based detectors.
- Optional redacted Gemini review adapter.
- Hybrid aggregation, profile helper and NYC Socrata API loader.
- Run `python -m project_b.evaluate` for synthetic-only measurements.
- Run `python -m project_b.data_loader` to download calendar-year 2023 source data.

Real NYC data profiling and metrics are pending; see `RESULTS_B.md`.

## Security

Copy `.env.example` to `.env` and add keys locally if needed. Never commit `.env`, API keys or sensitive source records.

## Recent implementation note

The old-regime Section 80D parent cap now uses a separate `parents_age` input rather than the taxpayer's age. Project B includes additional heuristic checks for obvious text-type changes, non-ISO date representations, invalid ZIP sentinels, injected descriptor/status contradictions, and near-duplicate candidates. These remain heuristics and must be validated against real data; they are not proof of complete detection coverage.
