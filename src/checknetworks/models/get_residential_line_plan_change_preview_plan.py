from typing import Literal

GetResidentialLinePlanChangePreviewPlan = Literal['payg', 'ultimate']

GET_RESIDENTIAL_LINE_PLAN_CHANGE_PREVIEW_PLAN_VALUES: set[GetResidentialLinePlanChangePreviewPlan] = { 'payg', 'ultimate',  }

def check_get_residential_line_plan_change_preview_plan(value: str) -> GetResidentialLinePlanChangePreviewPlan:
    if value in GET_RESIDENTIAL_LINE_PLAN_CHANGE_PREVIEW_PLAN_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_RESIDENTIAL_LINE_PLAN_CHANGE_PREVIEW_PLAN_VALUES!r}")
