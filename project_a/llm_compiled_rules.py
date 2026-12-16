"""Validated compiled-rule representation.

The model-generated rules should be reviewed by a human and stored as JSON.
This module intentionally executes only a narrow, safe declarative schema.
"""
import json
from .tax_calculator import slab_tax

def compile_rule_document(document: dict) -> dict:
    required = {"financial_year", "regime", "slabs", "standard_deduction", "cess_rate"}
    missing = required - set(document)
    if missing:
        raise ValueError(f"Missing rule keys: {sorted(missing)}")
    for row in document["slabs"]:
        if set(row) != {"upper", "rate"} or not 0 <= float(row["rate"]) <= 1:
            raise ValueError("Invalid slab row")
    return document

def execute_compiled_rules(gross_salary: int, rule_document: dict) -> dict:
    rules = compile_rule_document(rule_document)
    taxable = max(0, gross_salary - int(rules["standard_deduction"]))
    tax = slab_tax(taxable, tuple((float(x["upper"]), float(x["rate"])) for x in rules["slabs"]))
    rebate = min(tax, int(rules.get("rebate_max", 0))) if taxable <= int(rules.get("rebate_limit_income", -1)) else 0
    after = max(0, tax - rebate)
    cess = round(after * float(rules["cess_rate"]))
    return {"taxable_income": taxable, "tax_before_rebate": tax, "rebate": rebate,
            "cess": cess, "total_tax": after + cess}
