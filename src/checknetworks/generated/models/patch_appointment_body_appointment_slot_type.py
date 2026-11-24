from typing import Literal

PatchAppointmentBodyAppointmentSlotType = Literal['AHA', 'AM', 'CA', 'PM']

PATCH_APPOINTMENT_BODY_APPOINTMENT_SLOT_TYPE_VALUES: set[PatchAppointmentBodyAppointmentSlotType] = { 'AHA', 'AM', 'CA', 'PM',  }

def check_patch_appointment_body_appointment_slot_type(value: str) -> PatchAppointmentBodyAppointmentSlotType:
    if value in PATCH_APPOINTMENT_BODY_APPOINTMENT_SLOT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_APPOINTMENT_BODY_APPOINTMENT_SLOT_TYPE_VALUES!r}")
