from typing import Literal

ListNumbersType = Literal['fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'premium', 'thirteen', 'toll_free_1800']

LIST_NUMBERS_TYPE_VALUES: set[ListNumbersType] = { 'fixed', 'local_rate_1300', 'mobile', 'nz_0800', 'nz_geographic', 'nz_mobile', 'premium', 'thirteen', 'toll_free_1800',  }

def check_list_numbers_type(value: str) -> ListNumbersType:
    if value in LIST_NUMBERS_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBERS_TYPE_VALUES!r}")
