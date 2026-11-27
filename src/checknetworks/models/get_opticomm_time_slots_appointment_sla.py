from typing import Literal

GetOpticommTimeSlotsAppointmentSLA = Literal['Standard']

GET_OPTICOMM_TIME_SLOTS_APPOINTMENT_SLA_VALUES: set[GetOpticommTimeSlotsAppointmentSLA] = { 'Standard',  }

def check_get_opticomm_time_slots_appointment_sla(value: str) -> GetOpticommTimeSlotsAppointmentSLA:
    if value in GET_OPTICOMM_TIME_SLOTS_APPOINTMENT_SLA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OPTICOMM_TIME_SLOTS_APPOINTMENT_SLA_VALUES!r}")
