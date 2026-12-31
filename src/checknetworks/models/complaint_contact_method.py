from typing import Literal

ComplaintContactMethod = Literal['email', 'in_person', 'phone', 'portal', 'post', 'sms']

COMPLAINT_CONTACT_METHOD_VALUES: set[ComplaintContactMethod] = { 'email', 'in_person', 'phone', 'portal', 'post', 'sms',  }

def check_complaint_contact_method(value: str) -> ComplaintContactMethod:
    if value in COMPLAINT_CONTACT_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COMPLAINT_CONTACT_METHOD_VALUES!r}")
