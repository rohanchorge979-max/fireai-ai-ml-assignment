"""Optional Gemini query-time adapter. LLM output is advisory and must be checked."""
import os, json

def ask_gemini(prompt: str, model: str = "gemini-1.5-flash"):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("Set GEMINI_API_KEY to enable Gemini. No key is stored in this repository.")
    import google.generativeai as genai
    genai.configure(api_key=key)
    response = genai.GenerativeModel(model).generate_content(prompt)
    return response.text

def tax_query_time(user_case: str, official_rule_text: str):
    prompt = ("Use only the supplied rule text. If facts are missing, ask a question. "
              "Return JSON with assumptions, calculations, citations to clauses, and result. "
              "Do not invent tax provisions.\nRULES:\n" + official_rule_text +
              "\nUSER CASE:\n" + user_case)
    return ask_gemini(prompt)
