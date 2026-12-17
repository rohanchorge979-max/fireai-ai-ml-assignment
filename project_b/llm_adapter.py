"""Optional Gemini row review; redact likely contact data before transmission."""
import os,json,re

def review_rows(frame):
    if not os.getenv('GEMINI_API_KEY'):
        return {'status':'not_configured','alerts':[],'message':'Set GEMINI_API_KEY to enable Gemini review.'}
    from google import genai
    safe=frame.copy().astype(str)
    email=re.compile(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}')
    phone=re.compile(r'\b(?:\+?1[-. ]?)?\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b')
    for col in safe.columns:
        safe[col]=safe[col].map(lambda x:phone.sub('[REDACTED_PHONE]',email.sub('[REDACTED_EMAIL]',x)))
    prompt=('Review these redacted NYC 311 sample rows for semantic data-quality contradictions. '
      'Return JSON only: {"alerts":[{"row":integer,"reason":string,"problem":string}]}. '
      'Do not infer identities. Data:\n'+safe.to_json(orient='records'))
    client=genai.Client(api_key=os.environ['GEMINI_API_KEY'])
    response=client.models.generate_content(model=os.getenv('GEMINI_MODEL','gemini-2.0-flash'),contents=prompt)
    try:return {'status':'completed_advisory','alerts':json.loads(response.text).get('alerts',[])}
    except Exception:return {'status':'invalid_model_response','alerts':[],'raw_response':response.text[:1000]}
