from typing import Literal

CreateRetailPlanBodyMode = Literal['blank', 'clone', 'margin']

CREATE_RETAIL_PLAN_BODY_MODE_VALUES: set[CreateRetailPlanBodyMode] = { 'blank', 'clone', 'margin',  }

def check_create_retail_plan_body_mode(value: str) -> CreateRetailPlanBodyMode:
    if value in CREATE_RETAIL_PLAN_BODY_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_RETAIL_PLAN_BODY_MODE_VALUES!r}")
