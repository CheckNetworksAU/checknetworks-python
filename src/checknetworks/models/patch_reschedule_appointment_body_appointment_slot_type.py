from typing import Literal

PatchRescheduleAppointmentBodyAppointmentSlotType = Literal['AHA', 'AM', 'CA', 'PM']

PATCH_RESCHEDULE_APPOINTMENT_BODY_APPOINTMENT_SLOT_TYPE_VALUES: set[PatchRescheduleAppointmentBodyAppointmentSlotType] = { 'AHA', 'AM', 'CA', 'PM',  }

def check_patch_reschedule_appointment_body_appointment_slot_type(value: str) -> PatchRescheduleAppointmentBodyAppointmentSlotType:
    if value in PATCH_RESCHEDULE_APPOINTMENT_BODY_APPOINTMENT_SLOT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PATCH_RESCHEDULE_APPOINTMENT_BODY_APPOINTMENT_SLOT_TYPE_VALUES!r}")
