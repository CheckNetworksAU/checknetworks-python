from typing import Literal

GetDataCapacityDeliveryMode = Literal['l2', 'l3']

GET_DATA_CAPACITY_DELIVERY_MODE_VALUES: set[GetDataCapacityDeliveryMode] = { 'l2', 'l3',  }

def check_get_data_capacity_delivery_mode(value: str) -> GetDataCapacityDeliveryMode:
    if value in GET_DATA_CAPACITY_DELIVERY_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_CAPACITY_DELIVERY_MODE_VALUES!r}")
