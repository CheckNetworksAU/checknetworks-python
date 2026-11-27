from typing import Literal

GetSmsHistoryResponse200ResultsItemStatus = Literal['delivered', 'failed', 'pending']

GET_SMS_HISTORY_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES: set[GetSmsHistoryResponse200ResultsItemStatus] = { 'delivered', 'failed', 'pending',  }

def check_get_sms_history_response_200_results_item_status(value: str) -> GetSmsHistoryResponse200ResultsItemStatus:
    if value in GET_SMS_HISTORY_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_SMS_HISTORY_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES!r}")
