from typing import Literal

GetTrunkPlanChangePreviewType = Literal['payg', 'ultimate']

GET_TRUNK_PLAN_CHANGE_PREVIEW_TYPE_VALUES: set[GetTrunkPlanChangePreviewType] = { 'payg', 'ultimate',  }

def check_get_trunk_plan_change_preview_type(value: str) -> GetTrunkPlanChangePreviewType:
    if value in GET_TRUNK_PLAN_CHANGE_PREVIEW_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_TRUNK_PLAN_CHANGE_PREVIEW_TYPE_VALUES!r}")
