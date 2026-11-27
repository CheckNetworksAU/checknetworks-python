from typing import Literal

GetSmsHistoryResponse200ResultsItemDirection = Literal['inbound', 'outbound']

GET_SMS_HISTORY_RESPONSE_200_RESULTS_ITEM_DIRECTION_VALUES: set[GetSmsHistoryResponse200ResultsItemDirection] = { 'inbound', 'outbound',  }

def check_get_sms_history_response_200_results_item_direction(value: str) -> GetSmsHistoryResponse200ResultsItemDirection:
    if value in GET_SMS_HISTORY_RESPONSE_200_RESULTS_ITEM_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_SMS_HISTORY_RESPONSE_200_RESULTS_ITEM_DIRECTION_VALUES!r}")
