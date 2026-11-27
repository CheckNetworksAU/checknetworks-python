from typing import Literal

PatchOpticommAppointmentBodyEndUserContactItemContactType = Literal['Primary Contact', 'Secondary Contact']

PATCH_OPTICOMM_APPOINTMENT_BODY_END_USER_CONTACT_ITEM_CONTACT_TYPE_VALUES: set[PatchOpticommAppointmentBodyEndUserContactItemContactType] = { 'Primary Contact', 'Secondary Contact',  }

def check_patch_opticomm_appointment_body_end_user_contact_item_contact_type(value: str) -> PatchOpticommAppointmentBodyEndUserContactItemContactType:
    if value in PATCH_OPTICOMM_APPOINTMENT_BODY_END_USER_CONTACT_ITEM_CONTACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_OPTICOMM_APPOINTMENT_BODY_END_USER_CONTACT_ITEM_CONTACT_TYPE_VALUES!r}")
