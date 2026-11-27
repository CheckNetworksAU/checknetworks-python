from typing import Literal

ListNumbersFormat = Literal['csv', 'ndjson']

LIST_NUMBERS_FORMAT_VALUES: set[ListNumbersFormat] = { 'csv', 'ndjson',  }

def check_list_numbers_format(value: str) -> ListNumbersFormat:
    if value in LIST_NUMBERS_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBERS_FORMAT_VALUES!r}")
