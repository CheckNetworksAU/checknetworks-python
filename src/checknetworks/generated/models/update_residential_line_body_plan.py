from typing import Literal

UpdateResidentialLineBodyPlan = Literal['payg', 'ultimate']

UPDATE_RESIDENTIAL_LINE_BODY_PLAN_VALUES: set[UpdateResidentialLineBodyPlan] = { 'payg', 'ultimate',  }

def check_update_residential_line_body_plan(value: str) -> UpdateResidentialLineBodyPlan:
    if value in UPDATE_RESIDENTIAL_LINE_BODY_PLAN_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RESIDENTIAL_LINE_BODY_PLAN_VALUES!r}")
