from typing import Literal

GetCreditNoteResponse200ResultStatus = Literal['issued']

GET_CREDIT_NOTE_RESPONSE_200_RESULT_STATUS_VALUES: set[GetCreditNoteResponse200ResultStatus] = { 'issued',  }

def check_get_credit_note_response_200_result_status(value: str) -> GetCreditNoteResponse200ResultStatus:
    if value in GET_CREDIT_NOTE_RESPONSE_200_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_CREDIT_NOTE_RESPONSE_200_RESULT_STATUS_VALUES!r}")
