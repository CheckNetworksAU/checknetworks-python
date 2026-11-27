from typing import Literal

PatchOpticommAppointmentBodyAppointmentSlotAppointmentSlotType = Literal['AM', 'PM']

PATCH_OPTICOMM_APPOINTMENT_BODY_APPOINTMENT_SLOT_APPOINTMENT_SLOT_TYPE_VALUES: set[PatchOpticommAppointmentBodyAppointmentSlotAppointmentSlotType] = { 'AM', 'PM',  }

def check_patch_opticomm_appointment_body_appointment_slot_appointment_slot_type(value: str) -> PatchOpticommAppointmentBodyAppointmentSlotAppointmentSlotType:
    if value in PATCH_OPTICOMM_APPOINTMENT_BODY_APPOINTMENT_SLOT_APPOINTMENT_SLOT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_OPTICOMM_APPOINTMENT_BODY_APPOINTMENT_SLOT_APPOINTMENT_SLOT_TYPE_VALUES!r}")
