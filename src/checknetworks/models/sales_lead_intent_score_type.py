from typing import Literal

SalesLeadIntentScoreType = Literal['CustomerIntentScore']

SALES_LEAD_INTENT_SCORE_TYPE_VALUES: set[SalesLeadIntentScoreType] = { 'CustomerIntentScore',  }

def check_sales_lead_intent_score_type(value: str) -> SalesLeadIntentScoreType:
    if value in SALES_LEAD_INTENT_SCORE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SALES_LEAD_INTENT_SCORE_TYPE_VALUES!r}")
