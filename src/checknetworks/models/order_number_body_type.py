from typing import Literal

OrderNumberBodyType = Literal['fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'toll_free_1800']

ORDER_NUMBER_BODY_TYPE_VALUES: set[OrderNumberBodyType] = { 'fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'toll_free_1800',  }

def check_order_number_body_type(value: str) -> OrderNumberBodyType:
    if value in ORDER_NUMBER_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_NUMBER_BODY_TYPE_VALUES!r}")
