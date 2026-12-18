from typing import Literal

DataServiceDeliveryKind = Literal['carrier', 'internet', 'layer2', 'network', 'none']

DATA_SERVICE_DELIVERY_KIND_VALUES: set[DataServiceDeliveryKind] = { 'carrier', 'internet', 'layer2', 'network', 'none',  }

def check_data_service_delivery_kind(value: str) -> DataServiceDeliveryKind:
    if value in DATA_SERVICE_DELIVERY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_DELIVERY_KIND_VALUES!r}")
