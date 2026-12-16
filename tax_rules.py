"""Tax rule configuration. Verify all values against official Finance Acts before submission."""
from dataclasses import dataclass

@dataclass(frozen=True)
class RegimeRules:
    slabs: tuple
    standard_deduction: int
    rebate_limit_income: int
    rebate_max: int
    cess_rate: float = 0.04

# FY 2024-25 (AY 2025-26), individual below 60; salaried standard deduction.
# Old regime basic slab configuration; special-rate income is excluded by assignment scope.
FY24_25_OLD = RegimeRules(
    slabs=((250000, 0.00), (500000, 0.05), (1000000, 0.20), (float("inf"), 0.30)),
    standard_deduction=50000, rebate_limit_income=500000, rebate_max=12500
)
FY24_25_NEW = RegimeRules(
    slabs=((300000, 0.00), (600000, 0.05), (900000, 0.10),
           (1200000, 0.15), (1500000, 0.20), (float("inf"), 0.30)),
    standard_deduction=75000, rebate_limit_income=700000, rebate_max=25000
)

# FY 2025-26 (AY 2026-27), new regime. The assignment specifically asks to apply
# Finance Act 2025 new-regime slabs/rebate/related changes in Task 5.
FY25_26_NEW = RegimeRules(
    slabs=((400000, 0.00), (800000, 0.05), (1200000, 0.10),
           (1600000, 0.15), (2000000, 0.20), (2400000, 0.25),
           (float("inf"), 0.30)),
    standard_deduction=75000, rebate_limit_income=1200000, rebate_max=60000
)
