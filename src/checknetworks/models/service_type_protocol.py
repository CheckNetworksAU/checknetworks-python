from typing import Literal

ServiceTypeProtocol = Literal['IPoE', 'PPPoE']

SERVICE_TYPE_PROTOCOL_VALUES: set[ServiceTypeProtocol] = { 'IPoE', 'PPPoE',  }

def check_service_type_protocol(value: str) -> ServiceTypeProtocol:
    if value in SERVICE_TYPE_PROTOCOL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_TYPE_PROTOCOL_VALUES!r}")
