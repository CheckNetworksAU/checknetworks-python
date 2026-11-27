from typing import Literal

PortInRequestContactType = Literal['cr', 'sp']

PORT_IN_REQUEST_CONTACT_TYPE_VALUES: set[PortInRequestContactType] = { 'cr', 'sp',  }

def check_port_in_request_contact_type(value: str) -> PortInRequestContactType:
    if value in PORT_IN_REQUEST_CONTACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_IN_REQUEST_CONTACT_TYPE_VALUES!r}")
