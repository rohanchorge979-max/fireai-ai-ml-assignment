import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import pytest
from project_a.tax_calculator import TaxInput, calculate, slab_tax
from project_a.input_parser import parse_salary_description

def test_slab_tax_zero():
    assert slab_tax(0, ((250000, 0), (500000, .05), (float("inf"), .2))) == 0

def test_negative_salary_rejected():
    with pytest.raises(ValueError):
        calculate(TaxInput(-1))

def test_parser_asks_when_salary_missing():
    assert parse_salary_description("I earn a decent salary")["status"] == "clarification_required"

def test_parser_reads_single_salary():
    parsed = parse_salary_description("My annual salary is Rs 900000")
    assert parsed["data"]["gross_salary"] == 900000

def test_compare_returns_both_regimes():
    from project_a.tax_calculator import compare_regimes
    result = compare_regimes(TaxInput(900000))
    assert "old" in result and "new" in result
