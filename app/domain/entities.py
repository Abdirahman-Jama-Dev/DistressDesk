from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from typing import Optional
from datetime import date

class SourceType(str, Enum):
    TAX_DELINQUENT = "tax_delinquent"
    PREFORECLOSURE = "preforeclosure"
    PROBATE = "probate"

@dataclass(frozen=True, slots=True)
class Lead:
    source: str                          # use SourceType values
    county: Optional[str]
    address: Optional[str]
    city: Optional[str]
    state: Optional[str]
    zip: Optional[str]
    owner_name: Optional[str]
    apn: Optional[str]                   # parcel / APN
    balance_owed: Optional[float]
    case_number: Optional[str]
    filing_date: Optional[date]
    status: Optional[str]
    est_value: Optional[float]
    motivation_score: Optional[float]
