# Project A — Results and evidence status

## Reproducible local run

Run `python -m project_a.generate_cases`, `pytest -q`, and `python -m project_a.evaluate` (or `python run_all.py`). The generator creates 200 salary/regime/year/age combinations and 50 varied natural-language examples. `evaluation_local.json` records execution counts and elapsed time for this machine/run.

**Critical distinction:** generated cases are test inputs, not independent expected-tax ground truth. The expected-tax columns in `test_cases_200.csv` are deliberately blank until each case is checked against the Income Tax Department calculator. Therefore rupee-exact accuracy and the required 30 official comparisons are **NOT YET MEASURED**. Do not interpret self-consistency as legal correctness.

## Three approaches

1. Hand-coded deterministic calculator: `tax_calculator.py` and `tax_rules.py`.
2. Gemini at query time: `llm_tax.py`; requires `GEMINI_API_KEY`, uses `GEMINI_MODEL` (default `gemini-2.0-flash`). This is an advisory comparator and must be benchmarked against verified expected outputs.
3. LLM-compiled declarative rules: `compile_rules_with_gemini()` produces JSON; `compile_rule_document()` validates schema and ranges; execution uses a safe interpreter, never `exec()` or model-produced Python. A human must review the rule document before production use.

## Metrics status

| Metric | Rules | Gemini query-time | Gemini-compiled |
|---|---|---|---|
| Determinism | Deterministic for same input/rule version | Not guaranteed | Deterministic after reviewed rule freeze |
| Latency | Local measurement in evaluation JSON | Pending live API run | Compilation time and runtime pending |
| Cost / 1,000 | Local compute; no model fee | Pending Gemini usage/pricing evidence | One-time compilation plus local runtime; pending |
| Rupee-exact accuracy | Pending official expected values | Pending | Pending |
| Clause trace | Calculator notes/rule table | Model-provided, needs audit | Rule document version required |

## Law change log

FY 2024-25 and FY 2025-26 rule tables are separate. This codebase does not claim that every provision/edge case has been independently reviewed. Record elapsed implementation/review time, failures and silent failures only after a controlled before/after test using the official source text. No fabricated timing or failure counts are reported.

## Scope and known limitations

Salary-only, resident individual assumptions and normal slab-rate income. HRA is accepted as an already-computed eligible exemption; the calculator does not derive HRA from rent, salary components, city and other statutory conditions. Complex employer NPS, loss set-off, special-rate income, multiple employers, non-resident status and other income heads are not fully modelled. Review surcharge, marginal relief and rebate edge cases against Finance Acts and official calculator before relying on results.

## Required before claiming completion

- Fill expected values for at least 30 cases using saved official calculator evidence.
- Validate all 200 expected values under both regimes and both FYs.
- Run Gemini query-time and compiled-rule comparisons with the free Gemini tier; record model/version, request counts, latency and token/cost evidence.
- Repeat identical prompts 10 times and measure output variance.
