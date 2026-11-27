from typing import Literal

StepDelegationCreatedByType = Literal['apiKey', 'user']

STEP_DELEGATION_CREATED_BY_TYPE_VALUES: set[StepDelegationCreatedByType] = { 'apiKey', 'user',  }

def check_step_delegation_created_by_type(value: str) -> StepDelegationCreatedByType:
    if value in STEP_DELEGATION_CREATED_BY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {STEP_DELEGATION_CREATED_BY_TYPE_VALUES!r}")
