from typing import Literal

Layer2DestinationCarriersItem = Literal['nbn', 'opticomm']

LAYER_2_DESTINATION_CARRIERS_ITEM_VALUES: set[Layer2DestinationCarriersItem] = { 'nbn', 'opticomm',  }

def check_layer_2_destination_carriers_item(value: str) -> Layer2DestinationCarriersItem:
    if value in LAYER_2_DESTINATION_CARRIERS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LAYER_2_DESTINATION_CARRIERS_ITEM_VALUES!r}")
