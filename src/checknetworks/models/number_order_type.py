from typing import Literal

NumberOrderType = Literal['fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'toll_free_1800']

NUMBER_ORDER_TYPE_VALUES: set[NumberOrderType] = { 'fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'toll_free_1800',  }

def check_number_order_type(value: str) -> NumberOrderType:
    if value in NUMBER_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NUMBER_ORDER_TYPE_VALUES!r}")
