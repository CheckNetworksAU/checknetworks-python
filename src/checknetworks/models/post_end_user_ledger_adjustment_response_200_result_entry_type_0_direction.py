from typing import Literal

PostEndUserLedgerAdjustmentResponse200ResultEntryType0Direction = Literal['credit', 'debit']

POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_ENTRY_TYPE_0_DIRECTION_VALUES: set[PostEndUserLedgerAdjustmentResponse200ResultEntryType0Direction] = { 'credit', 'debit',  }

def check_post_end_user_ledger_adjustment_response_200_result_entry_type_0_direction(value: str) -> PostEndUserLedgerAdjustmentResponse200ResultEntryType0Direction:
    if value in POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_ENTRY_TYPE_0_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_ENTRY_TYPE_0_DIRECTION_VALUES!r}")
