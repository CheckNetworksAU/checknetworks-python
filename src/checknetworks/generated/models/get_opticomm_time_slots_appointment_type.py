from typing import Literal

GetOpticommTimeSlotsAppointmentType = Literal['Appointment']

GET_OPTICOMM_TIME_SLOTS_APPOINTMENT_TYPE_VALUES: set[GetOpticommTimeSlotsAppointmentType] = { 'Appointment',  }

def check_get_opticomm_time_slots_appointment_type(value: str) -> GetOpticommTimeSlotsAppointmentType:
    if value in GET_OPTICOMM_TIME_SLOTS_APPOINTMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OPTICOMM_TIME_SLOTS_APPOINTMENT_TYPE_VALUES!r}")
