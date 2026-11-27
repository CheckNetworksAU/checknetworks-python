from typing import Literal

EndUserAddressState = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

END_USER_ADDRESS_STATE_VALUES: set[EndUserAddressState] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_end_user_address_state(value: str) -> EndUserAddressState:
    if value in END_USER_ADDRESS_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_ADDRESS_STATE_VALUES!r}")
