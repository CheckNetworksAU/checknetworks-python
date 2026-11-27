from typing import Literal

PostEndUserLedgerAdjustmentResponse201ResultType = Literal['adjustment']

POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_TYPE_VALUES: set[PostEndUserLedgerAdjustmentResponse201ResultType] = { 'adjustment',  }

def check_post_end_user_ledger_adjustment_response_201_result_type(value: str) -> PostEndUserLedgerAdjustmentResponse201ResultType:
    if value in POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_TYPE_VALUES!r}")
