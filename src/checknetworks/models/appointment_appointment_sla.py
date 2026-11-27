from typing import Literal

AppointmentAppointmentSLA = Literal['Accelerated', 'Reduced Lead Time', 'Standard']

APPOINTMENT_APPOINTMENT_SLA_VALUES: set[AppointmentAppointmentSLA] = { 'Accelerated', 'Reduced Lead Time', 'Standard',  }

def check_appointment_appointment_sla(value: str) -> AppointmentAppointmentSLA:
    if value in APPOINTMENT_APPOINTMENT_SLA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {APPOINTMENT_APPOINTMENT_SLA_VALUES!r}")
