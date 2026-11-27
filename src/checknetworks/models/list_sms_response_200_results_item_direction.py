from typing import Literal

ListSmsResponse200ResultsItemDirection = Literal['inbound', 'outbound']

LIST_SMS_RESPONSE_200_RESULTS_ITEM_DIRECTION_VALUES: set[ListSmsResponse200ResultsItemDirection] = { 'inbound', 'outbound',  }

def check_list_sms_response_200_results_item_direction(value: str) -> ListSmsResponse200ResultsItemDirection:
    if value in LIST_SMS_RESPONSE_200_RESULTS_ITEM_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_SMS_RESPONSE_200_RESULTS_ITEM_DIRECTION_VALUES!r}")
