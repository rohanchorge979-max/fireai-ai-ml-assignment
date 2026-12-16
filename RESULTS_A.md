# Project A Results

## Status
**PENDING OFFICIAL VALIDATION.** Do not treat the starter tax engine as rupee-exact or complete.

| Measure | Rules | LLM at query time | LLM-compiled rules |
|---|---:|---:|---:|
| Rupee-exact accuracy | PENDING | PENDING | PENDING |
| Same-input repeat determinism (10 runs) | PENDING | PENDING | PENDING |
| Median latency | PENDING | PENDING | PENDING |
| Estimated cost / 1,000 requests | PENDING | PENDING | PENDING |
| Clause-level traceability | PENDING | PENDING | PENDING |

## Required validation still to do
- Create >=200 test cases with expected values for both regimes.
- Include boundaries around each slab, rebate threshold, deduction cap and surcharge threshold.
- Check >=30 cases against the official Income Tax Department calculator.
- Write 50 natural-language examples including Hinglish, incomplete and contradictory inputs.
- Implement/validate HRA exemption, 80C, 80CCD(1B), 80D including senior-citizen parents, self-occupied home-loan interest, surcharge and marginal relief.
- Apply FY 2025-26 changes to all three approaches and record elapsed time, broken cases and silent failures.
