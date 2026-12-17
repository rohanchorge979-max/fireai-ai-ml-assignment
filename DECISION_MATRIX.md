# Decision matrix (evidence-led; provisional)

| Component | Choice | Why | Evidence / status |
|---|---|---|---|
| Tax arithmetic | Rules | Exact, deterministic, auditable arithmetic | Local tests pass; official 30-case validation pending |
| Plain-language extraction | Hybrid: parser first, Gemini fallback | Structured fields should be extracted cheaply; ambiguity must trigger clarification | Parser examples generated; parser coverage/accuracy needs human-labelled evaluation |
| Tax query-time comparator | LLM | Useful comparison for natural-language interpretation/explanation, not authority for arithmetic | Gemini integration present; live benchmark pending |
| Compiled tax rules | LLM-assisted + validated declarative interpreter | One-time conversion with review; safe execution avoids arbitrary generated code | JSON schema validation present; legal review and change-time benchmark pending |
| NYC schema and impossible values | Rules | Low-cost, explainable checks | Synthetic tests; real data profiling pending |
| Batch anomalies/null spikes | Statistical/ML | Distribution shifts are batch-level patterns | Synthetic evaluation only; clean baseline and real data pending |
| Semantic complaint/descriptor conflicts | LLM review of selected redacted rows | Contextual judgement may help where deterministic mapping is brittle | Gemini adapter present; API and labelled evaluation pending |
| PII in free text | Rules/PII scanner | High-recall pattern scan; avoid sending raw PII to external model | Regex redaction implemented; false-positive/negative audit pending |
| Production pipeline | Hybrid | Rules on every row, statistics per batch, LLM only for selected ambiguous alerts | Design only; end-to-end real-data cost/latency pending |

No choice is labelled a measured winner until the required independent benchmark has been run. The assignment's scale target (50M rows/day, 120 customers) is a design projection, not an observed measurement.
