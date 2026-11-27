from typing import Literal

PostOpticommAppointmentsBodyAppointmentSLA = Literal['Standard']

POST_OPTICOMM_APPOINTMENTS_BODY_APPOINTMENT_SLA_VALUES: set[PostOpticommAppointmentsBodyAppointmentSLA] = { 'Standard',  }

def check_post_opticomm_appointments_body_appointment_sla(value: str) -> PostOpticommAppointmentsBodyAppointmentSLA:
    if value in POST_OPTICOMM_APPOINTMENTS_BODY_APPOINTMENT_SLA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_APPOINTMENTS_BODY_APPOINTMENT_SLA_VALUES!r}")
