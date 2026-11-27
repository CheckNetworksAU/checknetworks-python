from typing import Literal

PostEndUserLedgerAdjustmentResponse200ResultDirection = Literal['credit', 'debit']

POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_DIRECTION_VALUES: set[PostEndUserLedgerAdjustmentResponse200ResultDirection] = { 'credit', 'debit',  }

def check_post_end_user_ledger_adjustment_response_200_result_direction(value: str) -> PostEndUserLedgerAdjustmentResponse200ResultDirection:
    if value in POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_DIRECTION_VALUES!r}")
