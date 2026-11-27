from typing import Literal

StepDelegationStatus = Literal['cancelled', 'expired', 'sent', 'used']

STEP_DELEGATION_STATUS_VALUES: set[StepDelegationStatus] = { 'cancelled', 'expired', 'sent', 'used',  }

def check_step_delegation_status(value: str) -> StepDelegationStatus:
    if value in STEP_DELEGATION_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STEP_DELEGATION_STATUS_VALUES!r}")
