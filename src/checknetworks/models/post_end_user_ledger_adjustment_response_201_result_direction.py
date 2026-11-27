from typing import Literal

PostEndUserLedgerAdjustmentResponse201ResultDirection = Literal['credit', 'debit']

POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_DIRECTION_VALUES: set[PostEndUserLedgerAdjustmentResponse201ResultDirection] = { 'credit', 'debit',  }

def check_post_end_user_ledger_adjustment_response_201_result_direction(value: str) -> PostEndUserLedgerAdjustmentResponse201ResultDirection:
    if value in POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_DIRECTION_VALUES!r}")
