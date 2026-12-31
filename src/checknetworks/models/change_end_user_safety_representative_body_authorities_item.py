from typing import Literal

ChangeEndUserSafetyRepresentativeBodyAuthoritiesItem = Literal['billing', 'complaints', 'dfv', 'full', 'hardship', 'scam', 'technical']

CHANGE_END_USER_SAFETY_REPRESENTATIVE_BODY_AUTHORITIES_ITEM_VALUES: set[ChangeEndUserSafetyRepresentativeBodyAuthoritiesItem] = { 'billing', 'complaints', 'dfv', 'full', 'hardship', 'scam', 'technical',  }

def check_change_end_user_safety_representative_body_authorities_item(value: str) -> ChangeEndUserSafetyRepresentativeBodyAuthoritiesItem:
    if value in CHANGE_END_USER_SAFETY_REPRESENTATIVE_BODY_AUTHORITIES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHANGE_END_USER_SAFETY_REPRESENTATIVE_BODY_AUTHORITIES_ITEM_VALUES!r}")
