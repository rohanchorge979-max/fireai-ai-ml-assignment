"""Generate a deterministic 200-case input matrix and 50 varied NL examples.
Expected tax columns intentionally remain blank until independently checked against
Income Tax Department calculator evidence; calculated output is not ground truth.
"""
import csv,itertools
from pathlib import Path
OUT=Path(__file__).parent

def generate():
    salaries=[250000,300000,400000,500000,700000,750000,800000,1200000,1275000,1500000,2000000,2400000,2500000,5000000,7500000,10000000,20000000,50000000,600000,1800000,3200000,4200000,900000,1100000,3000000]
    rows=[]
    for year,regime,age,salary in itertools.product(['2024-25','2025-26'],['old','new'],[30,60],salaries):
        rows.append({'case_id':f'T{len(rows)+1:03d}','financial_year':year,'regime':regime,'gross_salary':salary,'age':age,'section_80c':150000 if regime=='old' else 0,'section_80ccd_1b':50000 if regime=='old' else 0,'expected_taxable_income':'','expected_total_tax':'','source':'PENDING official calculator validation'})
    with (OUT/'test_cases_200.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    prompts=[]
    forms=[
      'My annual gross salary is Rs {s:,} for FY 2025-26. Calculate under the new regime.',
      'FY 2024-25, old regime please. Salary INR {s:,} yearly.',
      'Meri yearly salary Rs {s:,} hai, new tax regime mein tax batao (FY 2025-26).',
      'I earn ₹{s:,} per annum. Which regime is better for FY 2024-25?',
      'Monthly salary Rs {m:,}; annualise it for FY 2025-26.',
      'Salary is {s:,} pa; not sure whether HRA is exempt.',
      'My CTC is Rs {s:,}; is that the same as gross taxable salary?',
      'FY 2025-26 salary Rs {s:,}, but I also have capital gains.',
      'I get Rs {s:,} yearly and pay 80C investments; how much tax?',
      'Rs {s:,} monthly or yearly? I am not sure; calculate tax.'
    ]
    for i in range(50):
        s=500000+i*100000;m=max(1,s//12)
        prompts.append({'example_id':f'NL{i+1:02d}','text':forms[i%len(forms)].format(s=s,m=m),'expected_status':'clarification_required' if i%10 in (5,6,7,9) else 'parsed','expected_gross_salary':s if i%10 not in (5,6,7,9) else ''})
    with (OUT/'natural_language_50.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=prompts[0]);w.writeheader();w.writerows(prompts)
    return len(rows),len(prompts)
if __name__=='__main__': print(generate())
