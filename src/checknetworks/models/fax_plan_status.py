from typing import Literal

FaxPlanStatus = Literal['closed', 'open']

FAX_PLAN_STATUS_VALUES: set[FaxPlanStatus] = { 'closed', 'open',  }

def check_fax_plan_status(value: str) -> FaxPlanStatus:
    if value in FAX_PLAN_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FAX_PLAN_STATUS_VALUES!r}")
