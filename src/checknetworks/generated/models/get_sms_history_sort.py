from typing import Literal

GetSmsHistorySort = Literal['-sentAt', 'sentAt']

GET_SMS_HISTORY_SORT_VALUES: set[GetSmsHistorySort] = { '-sentAt', 'sentAt',  }

def check_get_sms_history_sort(value: str) -> GetSmsHistorySort:
    if value in GET_SMS_HISTORY_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_SMS_HISTORY_SORT_VALUES!r}")
