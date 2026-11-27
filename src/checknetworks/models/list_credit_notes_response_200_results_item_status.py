from typing import Literal

ListCreditNotesResponse200ResultsItemStatus = Literal['issued']

LIST_CREDIT_NOTES_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES: set[ListCreditNotesResponse200ResultsItemStatus] = { 'issued',  }

def check_list_credit_notes_response_200_results_item_status(value: str) -> ListCreditNotesResponse200ResultsItemStatus:
    if value in LIST_CREDIT_NOTES_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CREDIT_NOTES_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES!r}")
