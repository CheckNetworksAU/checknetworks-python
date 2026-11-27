from typing import Literal

PostReserveAppointmentBodyAppointmentSLA = Literal['Accelerated', 'Reduced Lead Time', 'Standard']

POST_RESERVE_APPOINTMENT_BODY_APPOINTMENT_SLA_VALUES: set[PostReserveAppointmentBodyAppointmentSLA] = { 'Accelerated', 'Reduced Lead Time', 'Standard',  }

def check_post_reserve_appointment_body_appointment_sla(value: str) -> PostReserveAppointmentBodyAppointmentSLA:
    if value in POST_RESERVE_APPOINTMENT_BODY_APPOINTMENT_SLA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_RESERVE_APPOINTMENT_BODY_APPOINTMENT_SLA_VALUES!r}")
