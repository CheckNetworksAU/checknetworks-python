from typing import Literal

PostEndUserLedgerAdjustmentResponse200ResultEntryType0Type = Literal['credit_note', 'invoice']

POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_ENTRY_TYPE_0_TYPE_VALUES: set[PostEndUserLedgerAdjustmentResponse200ResultEntryType0Type] = { 'credit_note', 'invoice',  }

def check_post_end_user_ledger_adjustment_response_200_result_entry_type_0_type(value: str) -> PostEndUserLedgerAdjustmentResponse200ResultEntryType0Type:
    if value in POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_ENTRY_TYPE_0_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_ENTRY_TYPE_0_TYPE_VALUES!r}")
