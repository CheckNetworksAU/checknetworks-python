from typing import Literal

TimeSlotAppointmentSlotType = Literal['AHA', 'AM', 'CA', 'PM']

TIME_SLOT_APPOINTMENT_SLOT_TYPE_VALUES: set[TimeSlotAppointmentSlotType] = { 'AHA', 'AM', 'CA', 'PM',  }

def check_time_slot_appointment_slot_type(value: str) -> TimeSlotAppointmentSlotType:
    if value in TIME_SLOT_APPOINTMENT_SLOT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TIME_SLOT_APPOINTMENT_SLOT_TYPE_VALUES!r}")
