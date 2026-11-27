from typing import Literal

GetOpticommAppointmentsStatus = Literal['BOOKED', 'CANCELLED', 'COMPLETED', 'IN PROGRESS', 'INCOMPLETE', 'RESERVED']

GET_OPTICOMM_APPOINTMENTS_STATUS_VALUES: set[GetOpticommAppointmentsStatus] = { 'BOOKED', 'CANCELLED', 'COMPLETED', 'IN PROGRESS', 'INCOMPLETE', 'RESERVED',  }

def check_get_opticomm_appointments_status(value: str) -> GetOpticommAppointmentsStatus:
    if value in GET_OPTICOMM_APPOINTMENTS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OPTICOMM_APPOINTMENTS_STATUS_VALUES!r}")
