from typing import Literal

SearchResponse200ResultItemType = Literal['dataService', 'emergencyAddress', 'endUser', 'invoice', 'number', 'order', 'port', 'ticket', 'trunk']

SEARCH_RESPONSE_200_RESULT_ITEM_TYPE_VALUES: set[SearchResponse200ResultItemType] = { 'dataService', 'emergencyAddress', 'endUser', 'invoice', 'number', 'order', 'port', 'ticket', 'trunk',  }

def check_search_response_200_result_item_type(value: str) -> SearchResponse200ResultItemType:
    if value in SEARCH_RESPONSE_200_RESULT_ITEM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SEARCH_RESPONSE_200_RESULT_ITEM_TYPE_VALUES!r}")
