from typing import Literal

PatchAppointmentBodyEndUserContactType = Literal['Primary Contact', 'Secondary Contact']

PATCH_APPOINTMENT_BODY_END_USER_CONTACT_TYPE_VALUES: set[PatchAppointmentBodyEndUserContactType] = { 'Primary Contact', 'Secondary Contact',  }

def check_patch_appointment_body_end_user_contact_type(value: str) -> PatchAppointmentBodyEndUserContactType:
    if value in PATCH_APPOINTMENT_BODY_END_USER_CONTACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_APPOINTMENT_BODY_END_USER_CONTACT_TYPE_VALUES!r}")
