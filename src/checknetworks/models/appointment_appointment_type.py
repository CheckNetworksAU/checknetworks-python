from typing import Literal

AppointmentAppointmentType = Literal['Appointment', 'Commitment']

APPOINTMENT_APPOINTMENT_TYPE_VALUES: set[AppointmentAppointmentType] = { 'Appointment', 'Commitment',  }

def check_appointment_appointment_type(value: str) -> AppointmentAppointmentType:
    if value in APPOINTMENT_APPOINTMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {APPOINTMENT_APPOINTMENT_TYPE_VALUES!r}")
