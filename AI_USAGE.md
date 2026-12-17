# AI usage disclosure

AI assistance was used to inspect the starter scaffold, suggest code structure, draft documentation, and improve Python implementation. The developer must review and understand every submitted line, as required by the assignment.

- Gemini integration is provided through the official `google-genai` Python SDK and the `GEMINI_API_KEY` environment variable. No API key is included in this repository.
- Live Gemini calls were not executed in the current build environment; no model accuracy, latency or cost is claimed.
- Example of an AI/tool limitation caught during review: generated test inputs do not constitute independently verified expected tax values. The expected tax columns are intentionally left blank until checked against the official Income Tax Department calculator. Likewise, synthetic NYC-like data is not evidence about the real 2023 NYC dataset.
- Secrets must be stored in environment variables and never committed. Review/redact personal information before sending any records to an external LLM.
