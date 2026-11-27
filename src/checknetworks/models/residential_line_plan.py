from typing import Literal

ResidentialLinePlan = Literal['payg', 'ultimate']

RESIDENTIAL_LINE_PLAN_VALUES: set[ResidentialLinePlan] = { 'payg', 'ultimate',  }

def check_residential_line_plan(value: str) -> ResidentialLinePlan:
    if value in RESIDENTIAL_LINE_PLAN_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_PLAN_VALUES!r}")
