from typing import Literal

ListSmsSort = Literal['-sentAt', 'sentAt']

LIST_SMS_SORT_VALUES: set[ListSmsSort] = { '-sentAt', 'sentAt',  }

def check_list_sms_sort(value: str) -> ListSmsSort:
    if value in LIST_SMS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_SMS_SORT_VALUES!r}")
