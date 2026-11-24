from typing import Literal

CreateResidentialLineBodyPlan = Literal['payg', 'ultimate']

CREATE_RESIDENTIAL_LINE_BODY_PLAN_VALUES: set[CreateResidentialLineBodyPlan] = { 'payg', 'ultimate',  }

def check_create_residential_line_body_plan(value: str) -> CreateResidentialLineBodyPlan:
    if value in CREATE_RESIDENTIAL_LINE_BODY_PLAN_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_RESIDENTIAL_LINE_BODY_PLAN_VALUES!r}")
