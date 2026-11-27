from typing import Literal

StepDelegationAction = Literal['confirmAuthority', 'confirmPort', 'pickAppointment']

STEP_DELEGATION_ACTION_VALUES: set[StepDelegationAction] = { 'confirmAuthority', 'confirmPort', 'pickAppointment',  }

def check_step_delegation_action(value: str) -> StepDelegationAction:
    if value in STEP_DELEGATION_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STEP_DELEGATION_ACTION_VALUES!r}")
