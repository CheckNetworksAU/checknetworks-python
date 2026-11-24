from typing import Literal

ListSmsFormat = Literal['csv', 'ndjson']

LIST_SMS_FORMAT_VALUES: set[ListSmsFormat] = { 'csv', 'ndjson',  }

def check_list_sms_format(value: str) -> ListSmsFormat:
    if value in LIST_SMS_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_SMS_FORMAT_VALUES!r}")
