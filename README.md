# FireAI AI/ML Engineer Take-Home Assignment

This repository implements the two projects in the FireAI assignment:
- Project A: Indian salaried-income tax engine (rules, LLM-at-query-time, and LLM-compiled rules)
- Project B: NYC 311 data-quality profiling, corruption injection, detectors, and hybrid pipeline

## Important status note
This repository is a reproducible engineering starter, not a claim that every required evaluation has already been run.
Before submission:
1. Verify tax provisions against the official Income Tax Department / Finance Act material specified in the assignment.
2. Run Project A against the official calculator for at least 30 cases and record evidence.
3. Download the 2023 NYC 311 source data, profile it, and run Project B on a representative clean batch.
4. Configure Gemini only if a free-tier API key is available. Never commit API keys.
5. Replace every `PENDING` entry in the result reports with measured values.

## Requirements
Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python run_all.py
```

Optional Gemini support:
- Set `GEMINI_API_KEY` in your environment.
- The deterministic implementations and tests work without an API key.
- LLM results are not treated as ground truth.

## Project A
The calculation engine is deliberately separated from text parsing and LLM adapters.
The included tax configuration is an initial implementation and must be checked against the official sources for the applicable assessment years before being treated as rupee-exact legal advice. The scope is salary income only.

## Project B
The injector and detector suite operate on pandas DataFrames. A small synthetic sample is included for smoke tests. The assignment requires profiling the actual NYC 311 2023 dataset; synthetic smoke-test output must not be presented as raw-dataset findings.

## Reproducibility
`python run_all.py` runs deterministic smoke tests and writes machine-generated local outputs under `results/`.
LLM calls are optional and are excluded from the default offline run.
