from typing import Literal

ListNumbersHasEmergencyAddress = Literal['false', 'true']

LIST_NUMBERS_HAS_EMERGENCY_ADDRESS_VALUES: set[ListNumbersHasEmergencyAddress] = { 'false', 'true',  }

def check_list_numbers_has_emergency_address(value: str) -> ListNumbersHasEmergencyAddress:
    if value in LIST_NUMBERS_HAS_EMERGENCY_ADDRESS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_NUMBERS_HAS_EMERGENCY_ADDRESS_VALUES!r}")
