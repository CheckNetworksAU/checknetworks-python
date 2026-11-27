from typing import Literal

GetDataLayer2DestinationsCarrier = Literal['nbn', 'opticomm']

GET_DATA_LAYER_2_DESTINATIONS_CARRIER_VALUES: set[GetDataLayer2DestinationsCarrier] = { 'nbn', 'opticomm',  }

def check_get_data_layer_2_destinations_carrier(value: str) -> GetDataLayer2DestinationsCarrier:
    if value in GET_DATA_LAYER_2_DESTINATIONS_CARRIER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_LAYER_2_DESTINATIONS_CARRIER_VALUES!r}")
