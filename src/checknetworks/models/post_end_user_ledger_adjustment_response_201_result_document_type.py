from typing import Literal

PostEndUserLedgerAdjustmentResponse201ResultDocumentType = Literal['creditNote', 'invoice']

POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_DOCUMENT_TYPE_VALUES: set[PostEndUserLedgerAdjustmentResponse201ResultDocumentType] = { 'creditNote', 'invoice',  }

def check_post_end_user_ledger_adjustment_response_201_result_document_type(value: str) -> PostEndUserLedgerAdjustmentResponse201ResultDocumentType:
    if value in POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_DOCUMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_END_USER_LEDGER_ADJUSTMENT_RESPONSE_201_RESULT_DOCUMENT_TYPE_VALUES!r}")
