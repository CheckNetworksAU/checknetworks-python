from typing import Literal

ChangeEndUserSafetyRepresentativeBodyKind = Literal['advocate', 'authorised_representative', 'power_of_attorney']

CHANGE_END_USER_SAFETY_REPRESENTATIVE_BODY_KIND_VALUES: set[ChangeEndUserSafetyRepresentativeBodyKind] = { 'advocate', 'authorised_representative', 'power_of_attorney',  }

def check_change_end_user_safety_representative_body_kind(value: str) -> ChangeEndUserSafetyRepresentativeBodyKind:
    if value in CHANGE_END_USER_SAFETY_REPRESENTATIVE_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHANGE_END_USER_SAFETY_REPRESENTATIVE_BODY_KIND_VALUES!r}")
