from typing import Literal

GetRetailDocumentsResponse200ResultDocumentsItemState = Literal['outstanding', 'published', 'review_due']

GET_RETAIL_DOCUMENTS_RESPONSE_200_RESULT_DOCUMENTS_ITEM_STATE_VALUES: set[GetRetailDocumentsResponse200ResultDocumentsItemState] = { 'outstanding', 'published', 'review_due',  }

def check_get_retail_documents_response_200_result_documents_item_state(value: str) -> GetRetailDocumentsResponse200ResultDocumentsItemState:
    if value in GET_RETAIL_DOCUMENTS_RESPONSE_200_RESULT_DOCUMENTS_ITEM_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_RETAIL_DOCUMENTS_RESPONSE_200_RESULT_DOCUMENTS_ITEM_STATE_VALUES!r}")
