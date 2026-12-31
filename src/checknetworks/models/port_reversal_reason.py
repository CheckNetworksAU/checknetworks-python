from typing import Literal

PortReversalReason = Literal['customerCancelled', 'notAuthorised', 'portedInError']

PORT_REVERSAL_REASON_VALUES: set[PortReversalReason] = { 'customerCancelled', 'notAuthorised', 'portedInError',  }

def check_port_reversal_reason(value: str) -> PortReversalReason:
    if value in PORT_REVERSAL_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_REVERSAL_REASON_VALUES!r}")
