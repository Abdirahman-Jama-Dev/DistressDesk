from __future__ import annotations
from typing import Optional
from datetime import date
from .entities import SourceType

def clamp(n: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, n))

def score_lead(
    source: str,
    balance_owed: Optional[float],
    filing_date: Optional[date],
    today: Optional[date] = None,
) -> float:
    """
    Deterministic, pure scoring (0–100). No I/O.
    - Base: 30
    - Source weight: tax(<=+25 by owed), preforeclosure(+20), probate(+10)
    - Recency: up to +15 for fresh filings (decays ~every 14 days)
    """
    from datetime import date as _date
    today = today or _date.today()

    score = 30.0

    if source == SourceType.TAX_DELINQUENT.value:
        if balance_owed is not None and balance_owed > 0:
            score += clamp((balance_owed / 500.0) * 5.0, 0, 25)  # $500 owed ≈ +5
    elif source == SourceType.PREFORECLOSURE.value:
        score += 20.0
    elif source == SourceType.PROBATE.value:
        score += 10.0

    if filing_date is not None:
        days = (today - filing_date).days
        score += clamp(15.0 - (days / 14.0), 0.0, 15.0)

    return round(clamp(score, 0.0, 100.0), 1)
