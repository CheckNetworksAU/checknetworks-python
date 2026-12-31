from typing import Literal

PortReversalStatus = Literal['completed', 'refused', 'requested', 'sent']

PORT_REVERSAL_STATUS_VALUES: set[PortReversalStatus] = { 'completed', 'refused', 'requested', 'sent',  }

def check_port_reversal_status(value: str) -> PortReversalStatus:
    if value in PORT_REVERSAL_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_REVERSAL_STATUS_VALUES!r}")
