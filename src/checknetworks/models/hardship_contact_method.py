from typing import Literal

HardshipContactMethod = Literal['email', 'in_person', 'phone', 'portal', 'post', 'sms']

HARDSHIP_CONTACT_METHOD_VALUES: set[HardshipContactMethod] = { 'email', 'in_person', 'phone', 'portal', 'post', 'sms',  }

def check_hardship_contact_method(value: str) -> HardshipContactMethod:
    if value in HARDSHIP_CONTACT_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CONTACT_METHOD_VALUES!r}")
