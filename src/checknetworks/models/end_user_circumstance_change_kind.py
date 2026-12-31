from typing import Literal

EndUserCircumstanceChangeKind = Literal['death', 'guardianship_order', 'other']

END_USER_CIRCUMSTANCE_CHANGE_KIND_VALUES: set[EndUserCircumstanceChangeKind] = { 'death', 'guardianship_order', 'other',  }

def check_end_user_circumstance_change_kind(value: str) -> EndUserCircumstanceChangeKind:
    if value in END_USER_CIRCUMSTANCE_CHANGE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CIRCUMSTANCE_CHANGE_KIND_VALUES!r}")
