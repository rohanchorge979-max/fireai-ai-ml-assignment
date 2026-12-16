# AI Usage Note

This project was prepared with assistance from ChatGPT as a coding and explanation assistant.

## Intended use
- Convert the assignment brief into a project plan and repository structure.
- Draft starter Python modules, tests and documentation.
- Explain algorithms and help debug test failures.

## Human review required
- Verify every tax provision against the official sources specified in the assignment.
- Review all generated code and understand each function before submission.
- Run tests and record actual results; do not copy placeholder metrics as findings.
- Validate detector labels and alerts against the raw NYC 311 dataset.

## Example of an issue to investigate
The initial tax implementation is intentionally marked incomplete: it does not yet implement the complete HRA eligibility formula, all deduction conditions, surcharge/marginal relief, or official-calculator validation. This is documented rather than presenting an unverified result as correct.

## API keys
No credentials are included. If Gemini is enabled, provide `GEMINI_API_KEY` through the local environment and never commit `.env`.
