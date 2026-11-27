from typing import Literal

SalesLeadIntentScoreScore = Literal['High', 'Low', 'Medium']

SALES_LEAD_INTENT_SCORE_SCORE_VALUES: set[SalesLeadIntentScoreScore] = { 'High', 'Low', 'Medium',  }

def check_sales_lead_intent_score_score(value: str) -> SalesLeadIntentScoreScore:
    if value in SALES_LEAD_INTENT_SCORE_SCORE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SALES_LEAD_INTENT_SCORE_SCORE_VALUES!r}")
