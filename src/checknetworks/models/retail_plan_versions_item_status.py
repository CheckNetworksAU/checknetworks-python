from typing import Literal

RetailPlanVersionsItemStatus = Literal['draft', 'published', 'superseded']

RETAIL_PLAN_VERSIONS_ITEM_STATUS_VALUES: set[RetailPlanVersionsItemStatus] = { 'draft', 'published', 'superseded',  }

def check_retail_plan_versions_item_status(value: str) -> RetailPlanVersionsItemStatus:
    if value in RETAIL_PLAN_VERSIONS_ITEM_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RETAIL_PLAN_VERSIONS_ITEM_STATUS_VALUES!r}")
