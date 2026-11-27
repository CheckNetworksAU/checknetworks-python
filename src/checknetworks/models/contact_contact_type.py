from typing import Literal

ContactContactType = Literal['Technician']

CONTACT_CONTACT_TYPE_VALUES: set[ContactContactType] = { 'Technician',  }

def check_contact_contact_type(value: str) -> ContactContactType:
    if value in CONTACT_CONTACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTACT_CONTACT_TYPE_VALUES!r}")
