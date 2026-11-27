from typing import Literal

ListNumberOrdersStatus = Literal['cancelled', 'completed', 'draft', 'failed', 'pending']

LIST_NUMBER_ORDERS_STATUS_VALUES: set[ListNumberOrdersStatus] = { 'cancelled', 'completed', 'draft', 'failed', 'pending',  }

def check_list_number_orders_status(value: str) -> ListNumberOrdersStatus:
    if value in LIST_NUMBER_ORDERS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBER_ORDERS_STATUS_VALUES!r}")
