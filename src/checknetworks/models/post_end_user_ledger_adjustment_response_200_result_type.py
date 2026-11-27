from typing import Literal

PostEndUserLedgerAdjustmentResponse200ResultType = Literal['adjustment']

POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_TYPE_VALUES: set[PostEndUserLedgerAdjustmentResponse200ResultType] = { 'adjustment',  }

def check_post_end_user_ledger_adjustment_response_200_result_type(value: str) -> PostEndUserLedgerAdjustmentResponse200ResultType:
    if value in POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_TYPE_VALUES!r}")
