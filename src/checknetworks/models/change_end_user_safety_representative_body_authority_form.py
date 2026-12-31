from typing import Literal

ChangeEndUserSafetyRepresentativeBodyAuthorityForm = Literal['letter_of_authority', 'other', 'power_of_attorney']

CHANGE_END_USER_SAFETY_REPRESENTATIVE_BODY_AUTHORITY_FORM_VALUES: set[ChangeEndUserSafetyRepresentativeBodyAuthorityForm] = { 'letter_of_authority', 'other', 'power_of_attorney',  }

def check_change_end_user_safety_representative_body_authority_form(value: str) -> ChangeEndUserSafetyRepresentativeBodyAuthorityForm:
    if value in CHANGE_END_USER_SAFETY_REPRESENTATIVE_BODY_AUTHORITY_FORM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHANGE_END_USER_SAFETY_REPRESENTATIVE_BODY_AUTHORITY_FORM_VALUES!r}")
