from typing import Literal

ListSmsResponse200ResultsItemStatus = Literal['delivered', 'failed', 'pending']

LIST_SMS_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES: set[ListSmsResponse200ResultsItemStatus] = { 'delivered', 'failed', 'pending',  }

def check_list_sms_response_200_results_item_status(value: str) -> ListSmsResponse200ResultsItemStatus:
    if value in LIST_SMS_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_SMS_RESPONSE_200_RESULTS_ITEM_STATUS_VALUES!r}")
