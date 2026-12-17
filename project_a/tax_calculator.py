"""Explainable deterministic salary-only income-tax calculator.
Scope: resident individual below 60, normal-rate income, no capital gains/special rates.
HRA is accepted as the already-computed eligible exemption (not gross HRA).
"""
from dataclasses import dataclass,asdict
from .tax_rules import FY24_25_OLD,FY24_25_NEW,FY25_26_OLD,FY25_26_NEW
@dataclass
class TaxInput:
    gross_salary:int
    age:int=30
    hra_exemption:int=0
    section_80c:int=0
    section_80ccd_1b:int=0
    section_80d_self:int=0
    section_80d_parents:int=0
    home_loan_interest:int=0
    home_loan_eligible:bool=True
    employer_nps_80ccd_2:int=0
    parents_age:int=50
@dataclass
class TaxResult:
    regime:str; financial_year:str; gross_salary:int; taxable_income:int
    tax_before_rebate:int; rebate:int; surcharge:int; cess:int; total_tax:int; notes:list

def slab_tax(income,slabs):
    if income<0: raise ValueError('Income cannot be negative')
    low=0; total=0.0
    for high,rate in slabs:
        total += max(0,min(income,high)-low)*rate
        if income<=high: break
        low=high
    return int(round(total))
def _rules(year,regime):
    try:return {('2024-25','old'):FY24_25_OLD,('2024-25','new'):FY24_25_NEW,('2025-26','old'):FY25_26_OLD,('2025-26','new'):FY25_26_NEW}[(year,regime)]
    except KeyError: raise ValueError('Supported years: 2024-25 and 2025-26; regimes old/new')
def calculate(data:TaxInput,regime='new',financial_year='2024-25'):
    regime=regime.lower(); rules=_rules(financial_year,regime)
    for name in ('gross_salary','hra_exemption','section_80c','section_80ccd_1b','section_80d_self','section_80d_parents','home_loan_interest','employer_nps_80ccd_2'):
        value=getattr(data,name)
        if value<0: raise ValueError(f'{name} cannot be negative')
    if data.age<18: raise ValueError('This implementation is scoped to adults')
    if data.parents_age<0: raise ValueError('parents_age cannot be negative')
    notes=[f'Standard deduction: Rs {min(data.gross_salary,rules.standard_deduction):,}.']
    taxable=max(0,data.gross_salary-rules.standard_deduction)
    if regime=='old':
        hra=min(data.hra_exemption,taxable); c=min(data.section_80c,150000); nps=min(data.section_80ccd_1b,50000)
        self_cap=50000 if data.age>=60 else 25000
        parent_cap=50000 if data.parents_age>=60 else 25000
        med=min(data.section_80d_self,self_cap)+min(data.section_80d_parents,parent_cap)
        home=min(data.home_loan_interest,200000) if data.home_loan_eligible else 0
        deductions=hra+c+nps+med+home
        taxable=max(0,taxable-deductions)
        notes += [f'Eligible HRA exemption applied: Rs {hra:,}.',f'80C allowed: Rs {c:,}; 80CCD(1B): Rs {nps:,}.',f'80D allowed: Rs {med:,} (parent cap based on parents_age={data.parents_age}).',f'Self-occupied eligible home-loan interest: Rs {home:,}.']
    else:
        employer=min(data.employer_nps_80ccd_2, max(0,taxable))
        taxable=max(0,taxable-employer)
        notes.append(f'Old-regime-only exemptions/deductions not applied; eligible employer NPS deduction considered: Rs {employer:,}.')
    before=slab_tax(taxable,rules.slabs)
    rebate=min(before,rules.rebate_max) if taxable<=rules.rebate_limit_income else 0
    # Section 87A marginal relief at rebate threshold.
    if taxable>rules.rebate_limit_income:
        excess=taxable-rules.rebate_limit_income
        rebate=max(rebate,before-max(0, before-excess))
        # Above threshold, cap tax after rebate at tax on threshold + excess; threshold tax is fully rebated.
        rebate=max(rebate,before-excess) if before>excess else rebate
    after=max(0,before-rebate)
    surcharge=0
    for threshold,rate in zip(rules.surcharge_thresholds,rules.surcharge_rates):
        if taxable>threshold: surcharge=round(after*min(rate,rules.surcharge_cap))
    # Marginal relief on surcharge: total tax incl surcharge cannot exceed tax at threshold + excess income.
    if surcharge:
        applicable=max(t for t in rules.surcharge_thresholds if taxable>t)
        tax_at_threshold=slab_tax(applicable,rules.slabs)
        relief_cap=tax_at_threshold+taxable-applicable
        surcharge=min(surcharge,max(0,relief_cap-after))
    cess=round((after+surcharge)*rules.cess_rate)
    notes += [f'Rebate under section 87A: Rs {rebate:,}.',f'Surcharge after marginal relief, if applicable: Rs {surcharge:,}.','Health and Education Cess: 4% of income tax plus surcharge.','Scope limitation: resident individual below 60, salary-only, normal slab-rate income; special-rate income and complex exemptions are excluded.']
    return TaxResult(regime,financial_year,data.gross_salary,taxable,before,rebate,surcharge,cess,after+surcharge+cess,notes)
def compare_regimes(data,financial_year='2024-25'):
    old=asdict(calculate(data,'old',financial_year));new=asdict(calculate(data,'new',financial_year))
    return {'old':old,'new':new,'recommended':'old' if old['total_tax']<new['total_tax'] else 'new' if new['total_tax']<old['total_tax'] else 'tie'}
