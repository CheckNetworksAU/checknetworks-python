from typing import Literal

UpdateTrunkResponse200PlanChangeDirection = Literal['downgrade', 'upgrade']

UPDATE_TRUNK_RESPONSE_200_PLAN_CHANGE_DIRECTION_VALUES: set[UpdateTrunkResponse200PlanChangeDirection] = { 'downgrade', 'upgrade',  }

def check_update_trunk_response_200_plan_change_direction(value: str) -> UpdateTrunkResponse200PlanChangeDirection:
    if value in UPDATE_TRUNK_RESPONSE_200_PLAN_CHANGE_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_TRUNK_RESPONSE_200_PLAN_CHANGE_DIRECTION_VALUES!r}")
