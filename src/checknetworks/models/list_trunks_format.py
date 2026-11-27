from typing import Literal

ListTrunksFormat = Literal['csv', 'ndjson']

LIST_TRUNKS_FORMAT_VALUES: set[ListTrunksFormat] = { 'csv', 'ndjson',  }

def check_list_trunks_format(value: str) -> ListTrunksFormat:
    if value in LIST_TRUNKS_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_TRUNKS_FORMAT_VALUES!r}")
