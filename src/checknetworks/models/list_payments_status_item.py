from typing import Literal

ListPaymentsStatusItem = Literal['applied', 'reversed']

LIST_PAYMENTS_STATUS_ITEM_VALUES: set[ListPaymentsStatusItem] = { 'applied', 'reversed',  }

def check_list_payments_status_item(value: str) -> ListPaymentsStatusItem:
    if value in LIST_PAYMENTS_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENTS_STATUS_ITEM_VALUES!r}")
