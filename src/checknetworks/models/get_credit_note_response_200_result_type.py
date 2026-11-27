from typing import Literal

GetCreditNoteResponse200ResultType = Literal['credit_note']

GET_CREDIT_NOTE_RESPONSE_200_RESULT_TYPE_VALUES: set[GetCreditNoteResponse200ResultType] = { 'credit_note',  }

def check_get_credit_note_response_200_result_type(value: str) -> GetCreditNoteResponse200ResultType:
    if value in GET_CREDIT_NOTE_RESPONSE_200_RESULT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_CREDIT_NOTE_RESPONSE_200_RESULT_TYPE_VALUES!r}")
