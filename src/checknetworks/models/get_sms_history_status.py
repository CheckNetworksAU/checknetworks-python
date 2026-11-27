from typing import Literal

GetSmsHistoryStatus = Literal['delivered', 'failed', 'pending']

GET_SMS_HISTORY_STATUS_VALUES: set[GetSmsHistoryStatus] = { 'delivered', 'failed', 'pending',  }

def check_get_sms_history_status(value: str) -> GetSmsHistoryStatus:
    if value in GET_SMS_HISTORY_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_SMS_HISTORY_STATUS_VALUES!r}")
