from typing import Literal

PostEndUserLedgerAdjustmentResponse201ResultEntryType0Direction = Literal['credit', 'debit']

POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_ENTRY_TYPE_0_DIRECTION_VALUES: set[PostEndUserLedgerAdjustmentResponse201ResultEntryType0Direction] = { 'credit', 'debit',  }

def check_post_end_user_ledger_adjustment_response_201_result_entry_type_0_direction(value: str) -> PostEndUserLedgerAdjustmentResponse201ResultEntryType0Direction:
    if value in POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_ENTRY_TYPE_0_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_ENTRY_TYPE_0_DIRECTION_VALUES!r}")
