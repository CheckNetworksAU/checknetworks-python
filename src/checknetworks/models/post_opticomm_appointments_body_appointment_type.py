from typing import Literal

PostOpticommAppointmentsBodyAppointmentType = Literal['Appointment']

POST_OPTICOMM_APPOINTMENTS_BODY_APPOINTMENT_TYPE_VALUES: set[PostOpticommAppointmentsBodyAppointmentType] = { 'Appointment',  }

def check_post_opticomm_appointments_body_appointment_type(value: str) -> PostOpticommAppointmentsBodyAppointmentType:
    if value in POST_OPTICOMM_APPOINTMENTS_BODY_APPOINTMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_APPOINTMENTS_BODY_APPOINTMENT_TYPE_VALUES!r}")
