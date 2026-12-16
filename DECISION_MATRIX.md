# Decision Matrix (initial hypotheses; replace with measured evidence)

| Component/check | Initial choice | Why | Evidence required |
|---|---|---|---|
| Tax arithmetic | Rule | Exact arithmetic, deterministic, auditable | Official calculator comparison |
| Plain-language tax extraction | Hybrid | LLM may extract facts; validation layer asks when ambiguous | 50 prompts, parse accuracy |
| Tax rule updates | Reviewed compiled rules | Change rules as data, then validate | Update time and regression tests |
| Required schema/columns | Rule | Exact contract check is cheap | Corruption injection metrics |
| Date ordering / coordinate bounds | Rule | Explicit invariants | Recall and false-positive rate |
| Distribution shifts / null spikes | Statistical | Batch-level patterns need baselines | Clean vs corrupted batch metrics |
| Semantic text contradictions | LLM-assisted | Contextual language may exceed simple rules | Human-labelled sample and cost |
| PII in text | Rule/NER first; LLM excluded | Privacy and predictable pattern detection | Recall, precision, privacy review |
| Hybrid routing | Hybrid | Run cheap checks broadly; reserve expensive review for flagged samples | End-to-end throughput and cost |

