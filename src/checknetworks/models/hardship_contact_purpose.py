from typing import Literal

HardshipContactPurpose = Literal['credit_action', 'general', 'missed_instalment', 'review']

HARDSHIP_CONTACT_PURPOSE_VALUES: set[HardshipContactPurpose] = { 'credit_action', 'general', 'missed_instalment', 'review',  }

def check_hardship_contact_purpose(value: str) -> HardshipContactPurpose:
    if value in HARDSHIP_CONTACT_PURPOSE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CONTACT_PURPOSE_VALUES!r}")
