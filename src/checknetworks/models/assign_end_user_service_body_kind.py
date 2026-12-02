from typing import Literal

AssignEndUserServiceBodyKind = Literal['dataService', 'number', 'residentialLine', 'trunk']

ASSIGN_END_USER_SERVICE_BODY_KIND_VALUES: set[AssignEndUserServiceBodyKind] = { 'dataService', 'number', 'residentialLine', 'trunk',  }

def check_assign_end_user_service_body_kind(value: str) -> AssignEndUserServiceBodyKind:
    if value in ASSIGN_END_USER_SERVICE_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ASSIGN_END_USER_SERVICE_BODY_KIND_VALUES!r}")
