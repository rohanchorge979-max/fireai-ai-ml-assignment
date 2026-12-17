"""Local reproducibility checks; not independent tax-law validation."""
import csv,json,time
from pathlib import Path
from .tax_calculator import TaxInput,calculate
from .input_parser import parse_salary_description
BASE=Path(__file__).parent
def run():
    rows=list(csv.DictReader((BASE/'test_cases_200.csv').open()));start=time.perf_counter();matches=0
    for x in rows:
        d=TaxInput(int(x['gross_salary']),age=int(x['age']),section_80c=int(x['section_80c']),section_80ccd_1b=int(x['section_80ccd_1b']))
        result=calculate(d,x['regime'],x['financial_year'])
        matches += result.total_tax>=0 and result.taxable_income>=0
    nl=list(csv.DictReader((BASE/'natural_language_50.csv').open()));parsed=sum(parse_salary_description(x['text'])['status']=='parsed' for x in nl)
    result={'case_count':len(rows),'calculations_completed':matches,'plain_language_examples':len(nl),'plain_language_parsed':parsed,'elapsed_seconds':round(time.perf_counter()-start,6),'official_calculator_cases_completed':0,'warning':'Successful execution is not evidence of tax accuracy. Expected tax values require independent official validation.'}
    (BASE/'evaluation_local.json').write_text(json.dumps(result,indent=2));return result
if __name__=='__main__':print(json.dumps(run(),indent=2))
