from typing import Literal

AvailableTimeSlotAppointmentSlotType = Literal['AHA', 'AM', 'CA', 'PM']

AVAILABLE_TIME_SLOT_APPOINTMENT_SLOT_TYPE_VALUES: set[AvailableTimeSlotAppointmentSlotType] = { 'AHA', 'AM', 'CA', 'PM',  }

def check_available_time_slot_appointment_slot_type(value: str) -> AvailableTimeSlotAppointmentSlotType:
    if value in AVAILABLE_TIME_SLOT_APPOINTMENT_SLOT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {AVAILABLE_TIME_SLOT_APPOINTMENT_SLOT_TYPE_VALUES!r}")
