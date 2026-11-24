from typing import Literal

GetAddressesSearchStateTerritoryCode = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

GET_ADDRESSES_SEARCH_STATE_TERRITORY_CODE_VALUES: set[GetAddressesSearchStateTerritoryCode] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_get_addresses_search_state_territory_code(value: str) -> GetAddressesSearchStateTerritoryCode:
    if value in GET_ADDRESSES_SEARCH_STATE_TERRITORY_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ADDRESSES_SEARCH_STATE_TERRITORY_CODE_VALUES!r}")
