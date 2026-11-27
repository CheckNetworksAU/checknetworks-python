from typing import Literal

AppointmentEndUserType = Literal['Business', 'Residential']

APPOINTMENT_END_USER_TYPE_VALUES: set[AppointmentEndUserType] = { 'Business', 'Residential',  }

def check_appointment_end_user_type(value: str) -> AppointmentEndUserType:
    if value in APPOINTMENT_END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {APPOINTMENT_END_USER_TYPE_VALUES!r}")
