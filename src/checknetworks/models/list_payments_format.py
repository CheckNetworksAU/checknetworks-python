from typing import Literal

ListPaymentsFormat = Literal['csv', 'ndjson']

LIST_PAYMENTS_FORMAT_VALUES: set[ListPaymentsFormat] = { 'csv', 'ndjson',  }

def check_list_payments_format(value: str) -> ListPaymentsFormat:
    if value in LIST_PAYMENTS_FORMAT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENTS_FORMAT_VALUES!r}")
