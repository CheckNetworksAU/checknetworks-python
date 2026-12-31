from typing import Literal

CreateEndUserCircumstanceBodyKind = Literal['death', 'guardianship_order', 'other']

CREATE_END_USER_CIRCUMSTANCE_BODY_KIND_VALUES: set[CreateEndUserCircumstanceBodyKind] = { 'death', 'guardianship_order', 'other',  }

def check_create_end_user_circumstance_body_kind(value: str) -> CreateEndUserCircumstanceBodyKind:
    if value in CREATE_END_USER_CIRCUMSTANCE_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_CIRCUMSTANCE_BODY_KIND_VALUES!r}")
