"""Safe declarative rule compiler. Never executes model-produced Python code."""
from .tax_calculator import slab_tax
def compile_rule_document(document):
 required={'financial_year','regime','slabs','standard_deduction','cess_rate','rebate_limit_income','rebate_max'}
 if required-set(document): raise ValueError(f'Missing rule keys: {sorted(required-set(document))}')
 if document['regime'] not in ('old','new'): raise ValueError('Invalid regime')
 prev=0
 for row in document['slabs']:
  if set(row)!={'upper','rate'} or float(row['rate'])<0 or float(row['rate'])>1 or float(row['upper'])<=prev: raise ValueError('Invalid/non-increasing slab')
  prev=float(row['upper'])
 if not 0<=float(document['cess_rate'])<=.2: raise ValueError('Invalid cess rate')
 for k in ('standard_deduction','rebate_limit_income','rebate_max'):
  if int(document[k])<0: raise ValueError(f'{k} cannot be negative')
 return document
def execute_compiled_rules(gross_salary,rule_document):
 r=compile_rule_document(rule_document); taxable=max(0,int(gross_salary)-int(r['standard_deduction']))
 tax=slab_tax(taxable,tuple((float(x['upper']),float(x['rate'])) for x in r['slabs']))
 rebate=min(tax,int(r['rebate_max'])) if taxable<=int(r['rebate_limit_income']) else 0
 after=tax-rebate; cess=round(after*float(r['cess_rate']))
 return {'taxable_income':taxable,'tax_before_rebate':tax,'rebate':rebate,'cess':cess,'total_tax':after+cess}
