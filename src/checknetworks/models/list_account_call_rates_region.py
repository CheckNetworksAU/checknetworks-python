from typing import Literal

ListAccountCallRatesRegion = Literal['au_nz', 'international']

LIST_ACCOUNT_CALL_RATES_REGION_VALUES: set[ListAccountCallRatesRegion] = { 'au_nz', 'international',  }

def check_list_account_call_rates_region(value: str) -> ListAccountCallRatesRegion:
    if value in LIST_ACCOUNT_CALL_RATES_REGION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ACCOUNT_CALL_RATES_REGION_VALUES!r}")
