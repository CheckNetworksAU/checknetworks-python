from typing import Literal

ServiceTypeLayer = Literal['2', '3']

SERVICE_TYPE_LAYER_VALUES: set[ServiceTypeLayer] = { '2', '3',  }

def check_service_type_layer(value: str) -> ServiceTypeLayer:
    if value in SERVICE_TYPE_LAYER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TYPE_LAYER_VALUES!r}")
