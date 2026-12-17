"""Rule tables for resident individuals below 60; salary-only, normal-rate income.
Amounts are INR. Verify against Finance Acts before production use.
"""
from dataclasses import dataclass
@dataclass(frozen=True)
class RegimeRules:
    slabs: tuple
    standard_deduction: int
    rebate_limit_income: int
    rebate_max: int
    cess_rate: float=0.04
    surcharge_thresholds: tuple=()
    surcharge_rates: tuple=()
    surcharge_cap: float=0.37
FY24_25_OLD=RegimeRules(((250000,0),(500000,.05),(1000000,.20),(float('inf'),.30)),50000,500000,12500,surcharge_thresholds=(5000000,10000000,20000000,50000000),surcharge_rates=(.10,.15,.25,.37))
FY24_25_NEW=RegimeRules(((300000,0),(700000,.05),(1000000,.10),(1200000,.15),(1500000,.20),(float('inf'),.30)),75000,700000,25000,surcharge_thresholds=(5000000,10000000,20000000,50000000),surcharge_rates=(.10,.15,.25,.25),surcharge_cap=.25)
FY25_26_OLD=FY24_25_OLD
FY25_26_NEW=RegimeRules(((400000,0),(800000,.05),(1200000,.10),(1600000,.15),(2000000,.20),(2400000,.25),(float('inf'),.30)),75000,1200000,60000,surcharge_thresholds=(5000000,10000000,20000000,50000000),surcharge_rates=(.10,.15,.25,.25),surcharge_cap=.25)
