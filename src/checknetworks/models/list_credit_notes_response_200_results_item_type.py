from typing import Literal

ListCreditNotesResponse200ResultsItemType = Literal['credit_note']

LIST_CREDIT_NOTES_RESPONSE_200_RESULTS_ITEM_TYPE_VALUES: set[ListCreditNotesResponse200ResultsItemType] = { 'credit_note',  }

def check_list_credit_notes_response_200_results_item_type(value: str) -> ListCreditNotesResponse200ResultsItemType:
    if value in LIST_CREDIT_NOTES_RESPONSE_200_RESULTS_ITEM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CREDIT_NOTES_RESPONSE_200_RESULTS_ITEM_TYPE_VALUES!r}")
