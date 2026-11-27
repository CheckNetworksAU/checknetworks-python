from typing import Literal

SalesLeadType = Literal['CustomerIntentScore']

SALES_LEAD_TYPE_VALUES: set[SalesLeadType] = { 'CustomerIntentScore',  }

def check_sales_lead_type(value: str) -> SalesLeadType:
    if value in SALES_LEAD_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SALES_LEAD_TYPE_VALUES!r}")
