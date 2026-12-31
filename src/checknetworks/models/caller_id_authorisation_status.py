from typing import Literal

CallerIdAuthorisationStatus = Literal['approved', 'cancelled', 'pending', 'rejected', 'revoked']

CALLER_ID_AUTHORISATION_STATUS_VALUES: set[CallerIdAuthorisationStatus] = { 'approved', 'cancelled', 'pending', 'rejected', 'revoked',  }

def check_caller_id_authorisation_status(value: str) -> CallerIdAuthorisationStatus:
    if value in CALLER_ID_AUTHORISATION_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CALLER_ID_AUTHORISATION_STATUS_VALUES!r}")
