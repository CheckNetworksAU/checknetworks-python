from typing import Literal

GetDataServicesTechnologyItem = Literal['fttb', 'fttc', 'fttn', 'fttp', 'fw', 'hfc']

GET_DATA_SERVICES_TECHNOLOGY_ITEM_VALUES: set[GetDataServicesTechnologyItem] = { 'fttb', 'fttc', 'fttn', 'fttp', 'fw', 'hfc',  }

def check_get_data_services_technology_item(value: str) -> GetDataServicesTechnologyItem:
    if value in GET_DATA_SERVICES_TECHNOLOGY_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICES_TECHNOLOGY_ITEM_VALUES!r}")
