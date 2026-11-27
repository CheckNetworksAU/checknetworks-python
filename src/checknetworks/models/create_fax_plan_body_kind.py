from typing import Literal

CreateFaxPlanBodyKind = Literal['bundle', 'service']

CREATE_FAX_PLAN_BODY_KIND_VALUES: set[CreateFaxPlanBodyKind] = { 'bundle', 'service',  }

def check_create_fax_plan_body_kind(value: str) -> CreateFaxPlanBodyKind:
    if value in CREATE_FAX_PLAN_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_FAX_PLAN_BODY_KIND_VALUES!r}")
