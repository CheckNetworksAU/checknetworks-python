from typing import Literal

AvailableTimeSlotAppointmentLeadTime = Literal['', 'Standard']

AVAILABLE_TIME_SLOT_APPOINTMENT_LEAD_TIME_VALUES: set[AvailableTimeSlotAppointmentLeadTime] = { '', 'Standard',  }

def check_available_time_slot_appointment_lead_time(value: str) -> AvailableTimeSlotAppointmentLeadTime:
    if value in AVAILABLE_TIME_SLOT_APPOINTMENT_LEAD_TIME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {AVAILABLE_TIME_SLOT_APPOINTMENT_LEAD_TIME_VALUES!r}")
