import pytest
from project_a.tax_calculator import TaxInput,calculate,slab_tax
from project_a.input_parser import parse_salary_description
from project_a.llm_compiled_rules import compile_rule_document,execute_compiled_rules
def test_progressive_slab():assert slab_tax(500000,((250000,0),(500000,.05),(float('inf'),.2)))==12500
def test_new_regime_fy24_rebate_zero_tax():assert calculate(TaxInput(775000),'new','2024-25').total_tax==0
def test_new_regime_fy25_rebate_zero_tax():assert calculate(TaxInput(1275000),'new','2025-26').total_tax==0
def test_old_regime_deductions_reduce_taxable():
 a=calculate(TaxInput(1200000),'old','2024-25');b=calculate(TaxInput(1200000,section_80c=150000),'old','2024-25');assert b.taxable_income<a.taxable_income
def test_reject_negative():
 with pytest.raises(ValueError):calculate(TaxInput(-1))
def test_parser_monthly():assert parse_salary_description('My monthly salary is Rs 50000')['data']['gross_salary']==600000
def test_parser_ambiguous():assert parse_salary_description('salary is 50000 and 60000')['status']=='clarification_required'
def test_compiled_rule_validation():
 doc={'financial_year':'2024-25','regime':'new','slabs':[{'upper':300000,'rate':0},{'upper':float('inf'),'rate':.1}],'standard_deduction':0,'cess_rate':.04,'rebate_limit_income':0,'rebate_max':0}
 assert execute_compiled_rules(400000,doc)['total_tax']==10400
 doc['slabs'][1]['rate']=2
 with pytest.raises(ValueError):compile_rule_document(doc)
