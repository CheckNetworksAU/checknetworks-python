from typing import Literal

PsaPushState = Literal['failed', 'pending', 'sent', 'skipped']

PSA_PUSH_STATE_VALUES: set[PsaPushState] = { 'failed', 'pending', 'sent', 'skipped',  }

def check_psa_push_state(value: str) -> PsaPushState:
    if value in PSA_PUSH_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PSA_PUSH_STATE_VALUES!r}")
