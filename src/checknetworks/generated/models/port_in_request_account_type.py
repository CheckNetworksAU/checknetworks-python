from typing import Literal

PortInRequestAccountType = Literal['postpaid', 'prepaid']

PORT_IN_REQUEST_ACCOUNT_TYPE_VALUES: set[PortInRequestAccountType] = { 'postpaid', 'prepaid',  }

def check_port_in_request_account_type(value: str) -> PortInRequestAccountType:
    if value in PORT_IN_REQUEST_ACCOUNT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_IN_REQUEST_ACCOUNT_TYPE_VALUES!r}")
