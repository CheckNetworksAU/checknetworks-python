from typing import Literal

AuthorityCopyRequestStatus = Literal['overdue', 'passedOn', 'requested', 'uploaded']

AUTHORITY_COPY_REQUEST_STATUS_VALUES: set[AuthorityCopyRequestStatus] = { 'overdue', 'passedOn', 'requested', 'uploaded',  }

def check_authority_copy_request_status(value: str) -> AuthorityCopyRequestStatus:
    if value in AUTHORITY_COPY_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {AUTHORITY_COPY_REQUEST_STATUS_VALUES!r}")
