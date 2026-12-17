"""Conservative plain-language salary parser; ambiguous amounts trigger clarification."""
import re
AMOUNT=re.compile(r'(?:rs\.?|inr|₹)\s*([0-9][0-9,]*(?:\.[0-9]+)?)',re.I)
def parse_salary_description(text):
    s=text.lower(); matches=AMOUNT.findall(s)
    if not matches:
        return {'status':'clarification_required','question':'Please provide the salary amount with Rs/INR/₹ and confirm whether it is monthly or annual.'}
    vals=[float(x.replace(',','')) for x in matches]
    if len(vals)!=1:
        return {'status':'clarification_required','question':'I found multiple currency amounts. Which one is your gross salary?','candidate_amounts':vals}
    amount=vals[0]
    if 'month' in s: amount*=12
    elif not any(k in s for k in ('annual','year','yearly','per annum','p.a.','pa','ctc')):
        return {'status':'clarification_required','question':'Is this monthly or annual salary?'}
    return {'status':'parsed','data':{'gross_salary':int(round(amount))},'assumptions':['Currency amount interpreted as annual gross salary in INR.']}
