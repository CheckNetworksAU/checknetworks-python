from typing import Literal

GetSmsHistoryFormat = Literal['csv', 'ndjson']

GET_SMS_HISTORY_FORMAT_VALUES: set[GetSmsHistoryFormat] = { 'csv', 'ndjson',  }

def check_get_sms_history_format(value: str) -> GetSmsHistoryFormat:
    if value in GET_SMS_HISTORY_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_SMS_HISTORY_FORMAT_VALUES!r}")
