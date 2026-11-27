from typing import Literal

PortInRequestPortType = Literal['CatA', 'CatC', 'Inbound', 'Mob']

PORT_IN_REQUEST_PORT_TYPE_VALUES: set[PortInRequestPortType] = { 'CatA', 'CatC', 'Inbound', 'Mob',  }

def check_port_in_request_port_type(value: str) -> PortInRequestPortType:
    if value in PORT_IN_REQUEST_PORT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_IN_REQUEST_PORT_TYPE_VALUES!r}")
