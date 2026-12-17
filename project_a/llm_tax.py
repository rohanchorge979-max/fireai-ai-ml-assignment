"""Gemini query-time tax comparator. Output is experimental and never authoritative."""
import os, json
SYSTEM = '''You are a tax-rule reasoning comparator, not a tax authority. Use ONLY the supplied approved rule text. Do not invent law. If facts are missing or ambiguous, return status=clarification_required and ask a concise question. Otherwise return JSON with status, financial_year, regime, taxable_income, tax_before_rebate, rebate, surcharge, cess, total_tax, assumptions, clause_trace. State uncertainty. Do not claim official validation.'''

def ask_gemini(prompt, model=None):
    key=os.getenv('GEMINI_API_KEY')
    if not key: raise RuntimeError('GEMINI_API_KEY is not configured; Gemini comparison not run.')
    from google import genai
    client=genai.Client(api_key=key)
    response=client.models.generate_content(model=model or os.getenv('GEMINI_MODEL','gemini-2.0-flash'),contents=prompt)
    return response.text

def tax_query_time(user_case, official_rule_text):
    return ask_gemini(SYSTEM+'\nAPPROVED RULE TEXT:\n'+official_rule_text+'\nUSER CASE:\n'+user_case)

def compile_rules_with_gemini(rule_text, financial_year, regime):
    """Ask Gemini for JSON-only declarative data; caller must review before use."""
    prompt=('Convert the following tax provisions into JSON only with keys financial_year, regime, '
      'slabs (array of {upper,rate}), standard_deduction, rebate_limit_income, rebate_max, cess_rate. '
      'Use upper=1e30 for final slab. Do not add unsupported fields.\n'
      f'financial_year={financial_year}; regime={regime}\nPROVISIONS:\n{rule_text}')
    raw=ask_gemini(prompt)
    raw=raw.strip().removeprefix('```json').removesuffix('```').strip()
    doc=json.loads(raw)
    from .llm_compiled_rules import compile_rule_document
    return compile_rule_document(doc)
