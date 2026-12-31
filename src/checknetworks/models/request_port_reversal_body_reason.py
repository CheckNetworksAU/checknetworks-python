from typing import Literal

RequestPortReversalBodyReason = Literal['customerCancelled', 'notAuthorised', 'portedInError']

REQUEST_PORT_REVERSAL_BODY_REASON_VALUES: set[RequestPortReversalBodyReason] = { 'customerCancelled', 'notAuthorised', 'portedInError',  }

def check_request_port_reversal_body_reason(value: str) -> RequestPortReversalBodyReason:
    if value in REQUEST_PORT_REVERSAL_BODY_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REQUEST_PORT_REVERSAL_BODY_REASON_VALUES!r}")
