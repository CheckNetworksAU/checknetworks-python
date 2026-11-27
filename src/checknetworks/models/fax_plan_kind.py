from typing import Literal

FaxPlanKind = Literal['bundle', 'service']

FAX_PLAN_KIND_VALUES: set[FaxPlanKind] = { 'bundle', 'service',  }

def check_fax_plan_kind(value: str) -> FaxPlanKind:
    if value in FAX_PLAN_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {FAX_PLAN_KIND_VALUES!r}")
