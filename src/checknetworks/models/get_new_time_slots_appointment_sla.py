from typing import Literal

GetNewTimeSlotsAppointmentSLA = Literal['Accelerated', 'Reduced Lead Time', 'Standard']

GET_NEW_TIME_SLOTS_APPOINTMENT_SLA_VALUES: set[GetNewTimeSlotsAppointmentSLA] = { 'Accelerated', 'Reduced Lead Time', 'Standard',  }

def check_get_new_time_slots_appointment_sla(value: str) -> GetNewTimeSlotsAppointmentSLA:
    if value in GET_NEW_TIME_SLOTS_APPOINTMENT_SLA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_NEW_TIME_SLOTS_APPOINTMENT_SLA_VALUES!r}")
