from typing import Literal

ListEmergencyAddressesSort = Literal['-createdAt', '-label', '-updatedAt', 'createdAt', 'label', 'updatedAt']

LIST_EMERGENCY_ADDRESSES_SORT_VALUES: set[ListEmergencyAddressesSort] = { '-createdAt', '-label', '-updatedAt', 'createdAt', 'label', 'updatedAt',  }

def check_list_emergency_addresses_sort(value: str) -> ListEmergencyAddressesSort:
    if value in LIST_EMERGENCY_ADDRESSES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_EMERGENCY_ADDRESSES_SORT_VALUES!r}")
