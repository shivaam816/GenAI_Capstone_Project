"""
What-If Calculator Agent
Performs amortization and prepayment simulations.
"""

import pandas as pd, math
from utils.mlflow_logger import log_event

def compute_emi(principal, rate, tenure):
    r = rate / (12 * 100)
    return (principal * r * (1 + r) ** tenure) / ((1 + r) ** tenure - 1)

def whatif_calculator_agent(principal, rate, tenure, prepayment=0):
    try:
        emi = compute_emi(principal, rate, tenure)
        total_paid = emi * tenure
        savings = 0

        if prepayment > 0:
            # Rough estimation of new total after prepayment
            remaining = principal - prepayment
            new_emi = compute_emi(remaining, rate, tenure)
            new_total = new_emi * tenure
            savings = total_paid - new_total

        result = {
            "emi": round(emi, 2),
            "total_paid": round(total_paid, 2),
            "savings_if_prepay": round(savings, 2),
        }
        log_event("WhatIfCalculator", {"P": principal, "R": rate, "N": tenure}, result)
        return result
    except Exception as e:
        return {"error": str(e)}
