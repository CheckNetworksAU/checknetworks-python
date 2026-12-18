from typing import Literal

PostEndUserLedgerAdjustmentResponse200ResultDocumentType = Literal['creditNote', 'invoice']

POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_DOCUMENT_TYPE_VALUES: set[PostEndUserLedgerAdjustmentResponse200ResultDocumentType] = { 'creditNote', 'invoice',  }

def check_post_end_user_ledger_adjustment_response_200_result_document_type(value: str) -> PostEndUserLedgerAdjustmentResponse200ResultDocumentType:
    if value in POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_DOCUMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_200_RESULT_DOCUMENT_TYPE_VALUES!r}")
