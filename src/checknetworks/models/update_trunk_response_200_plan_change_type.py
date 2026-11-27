from typing import Literal

UpdateTrunkResponse200PlanChangeType = Literal['payg', 'ultimate']

UPDATE_TRUNK_RESPONSE_200_PLAN_CHANGE_TYPE_VALUES: set[UpdateTrunkResponse200PlanChangeType] = { 'payg', 'ultimate',  }

def check_update_trunk_response_200_plan_change_type(value: str) -> UpdateTrunkResponse200PlanChangeType:
    if value in UPDATE_TRUNK_RESPONSE_200_PLAN_CHANGE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_TRUNK_RESPONSE_200_PLAN_CHANGE_TYPE_VALUES!r}")
