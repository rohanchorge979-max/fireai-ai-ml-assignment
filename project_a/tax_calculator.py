"""Deterministic tax calculator for salary-only cases.

Important: This baseline handles ordinary slab-rate income and selected deductions.
HRA exemption, 80C/80CCD(1B)/80D, home-loan interest, surcharge and marginal relief
are exposed as explicit TODOs rather than silently guessed. Complete and validate
these before claiming full assignment coverage.
"""
from dataclasses import dataclass, asdict
from typing import Optional
from .tax_rules import FY24_25_OLD, FY24_25_NEW, FY25_26_NEW, RegimeRules

@dataclass
class TaxInput:
    gross_salary: int
    age: int = 30
    hra_exemption: int = 0
    section_80c: int = 0
    section_80ccd_1b: int = 0
    section_80d_self: int = 0
    section_80d_parents: int = 0
    home_loan_interest: int = 0

@dataclass
class TaxResult:
    regime: str
    financial_year: str
    gross_salary: int
    taxable_income: int
    tax_before_rebate: int
    rebate: int
    cess: int
    total_tax: int
    notes: list

def slab_tax(taxable_income: int, slabs: tuple) -> int:
    """Progressive slab calculation; slab tuples hold upper bound and marginal rate."""
    lower, tax = 0, 0.0
    for upper, rate in slabs:
        amount = max(0, min(taxable_income, upper) - lower)
        tax += amount * rate
        if taxable_income <= upper:
            break
        lower = upper
    return round(tax)

def _deductions(data: TaxInput, regime: str, rules: RegimeRules) -> tuple[int, list]:
    notes = [f"Standard deduction: Rs {rules.standard_deduction:,}"]
    taxable = max(0, data.gross_salary - rules.standard_deduction)
    if regime == "old":
        # Provisional caps; eligibility and HRA formula must be validated from official sources.
        allowed_80c = min(max(data.section_80c, 0), 150000)
        allowed_80ccd = min(max(data.section_80ccd_1b, 0), 50000)
        allowed_80d = min(max(data.section_80d_self, 0), 25000 if data.age < 60 else 50000)
        parent_cap = 50000 if data.age >= 60 else 25000
        allowed_parent = min(max(data.section_80d_parents, 0), parent_cap)
        # Home-loan interest cap is normally Rs 2 lakh for qualifying self-occupied property.
        allowed_home = min(max(data.home_loan_interest, 0), 200000)
        deductions = allowed_80c + allowed_80ccd + allowed_80d + allowed_parent + allowed_home + max(data.hra_exemption, 0)
        taxable = max(0, taxable - deductions)
        notes.append("Old-regime deductions applied using provisional caps; verify eligibility and interactions.")
    else:
        notes.append("Old-regime exemptions/deductions are not applied in the new-regime baseline.")
    return taxable, notes

def calculate(data: TaxInput, regime: str = "new", financial_year: str = "2024-25") -> TaxResult:
    regime = regime.lower()
    if regime not in {"old", "new"}:
        raise ValueError("regime must be 'old' or 'new'")
    if data.gross_salary < 0:
        raise ValueError("gross_salary cannot be negative")
    if financial_year == "2024-25":
        rules = FY24_25_OLD if regime == "old" else FY24_25_NEW
    elif financial_year == "2025-26" and regime == "new":
        rules = FY25_26_NEW
    elif financial_year == "2025-26" and regime == "old":
        # Old regime is unchanged for the baseline; explicitly reuse FY24-25 old rules.
        rules = FY24_25_OLD
    else:
        raise ValueError("Supported years: 2024-25 and 2025-26")
    taxable, notes = _deductions(data, regime, rules)
    before = slab_tax(taxable, rules.slabs)
    rebate = min(before, rules.rebate_max) if taxable <= rules.rebate_limit_income else 0
    after_rebate = max(0, before - rebate)
    cess = round(after_rebate * rules.cess_rate)
    total = after_rebate + cess
    notes.append("Surcharge/marginal relief and detailed eligibility rules are not yet implemented.")
    return TaxResult(regime, financial_year, data.gross_salary, taxable, before, rebate, cess, total, notes)

def compare_regimes(data: TaxInput, financial_year="2024-25"):
    old = calculate(data, "old", financial_year)
    new = calculate(data, "new", financial_year)
    return {"old": asdict(old), "new": asdict(new),
            "recommended": "old" if old.total_tax < new.total_tax else "new"}
