from typing import Literal

ListActiveCallsResponse200ResultsItemDirectionType3Type1 = Literal['inbound', 'outbound']

LIST_ACTIVE_CALLS_RESPONSE_200_RESULTS_ITEM_DIRECTION_TYPE_3_TYPE_1_VALUES: set[ListActiveCallsResponse200ResultsItemDirectionType3Type1] = { 'inbound', 'outbound',  }

def check_list_active_calls_response_200_results_item_direction_type_3_type_1(value: str) -> ListActiveCallsResponse200ResultsItemDirectionType3Type1:
    if value in LIST_ACTIVE_CALLS_RESPONSE_200_RESULTS_ITEM_DIRECTION_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ACTIVE_CALLS_RESPONSE_200_RESULTS_ITEM_DIRECTION_TYPE_3_TYPE_1_VALUES!r}")
