from typing import Literal

GetSearchStateTerritoryCode = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

GET_SEARCH_STATE_TERRITORY_CODE_VALUES: set[GetSearchStateTerritoryCode] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_get_search_state_territory_code(value: str) -> GetSearchStateTerritoryCode:
    if value in GET_SEARCH_STATE_TERRITORY_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_SEARCH_STATE_TERRITORY_CODE_VALUES!r}")
