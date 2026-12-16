# Project B Results

## Status
**PENDING RAW NYC 311 2023 DATA RUN.** The included demo uses synthetic rows only.

| Problem type | Rules detection | Statistical/ML detection | LLM review | False alarm rate |
|---|---:|---:|---:|---:|
| Renamed/dropped column | PENDING | PENDING | PENDING | PENDING |
| Column type change | PENDING | PENDING | PENDING | PENDING |
| Date format switch | PENDING | PENDING | PENDING | PENDING |
| Latitude/longitude swapped | PENDING | PENDING | PENDING | PENDING |
| Exact duplicates | PENDING | PENDING | PENDING | PENDING |
| Near-duplicates | PENDING | PENDING | PENDING | PENDING |
| Agency null spike | PENDING | PENDING | PENDING | PENDING |
| Closed before created | PENDING | PENDING | PENDING | PENDING |
| ZIP/borough inconsistency | PENDING | PENDING | PENDING | PENDING |
| Complaint/descriptor inconsistency | PENDING | PENDING | PENDING | PENDING |
| Resolution/status contradiction | PENDING | PENDING | PENDING | PENDING |
| Personal data in text | PENDING | PENDING | PENDING | PENDING |

## Required next run
1. Obtain NYC 311 Service Requests data filtered to Created Date in calendar year 2023.
2. Profile null rates, duplicate rates, invalid dates, coordinate ranges, category frequencies and text fields.
3. Save raw-data counts and representative examples (redact personal data).
4. Inject each corruption at controlled rates with fixed seeds and retain row-level labels.
5. Measure recall/detection rate, false-positive rate on clean batches, throughput and cost per million rows.
6. Benchmark a laptop run and document the machine specification.
