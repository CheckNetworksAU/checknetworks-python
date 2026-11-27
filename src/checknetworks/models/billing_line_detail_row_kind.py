from typing import Literal

BillingLineDetailRowKind = Literal['burst_settlement', 'call']

BILLING_LINE_DETAIL_ROW_KIND_VALUES: set[BillingLineDetailRowKind] = { 'burst_settlement', 'call',  }

def check_billing_line_detail_row_kind(value: str) -> BillingLineDetailRowKind:
    if value in BILLING_LINE_DETAIL_ROW_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BILLING_LINE_DETAIL_ROW_KIND_VALUES!r}")
