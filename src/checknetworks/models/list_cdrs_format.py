from typing import Literal

ListCdrsFormat = Literal['csv', 'ndjson']

LIST_CDRS_FORMAT_VALUES: set[ListCdrsFormat] = { 'csv', 'ndjson',  }

def check_list_cdrs_format(value: str) -> ListCdrsFormat:
    if value in LIST_CDRS_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CDRS_FORMAT_VALUES!r}")
