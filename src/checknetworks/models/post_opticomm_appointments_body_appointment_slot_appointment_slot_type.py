from typing import Literal

PostOpticommAppointmentsBodyAppointmentSlotAppointmentSlotType = Literal['AM', 'PM']

POST_OPTICOMM_APPOINTMENTS_BODY_APPOINTMENT_SLOT_APPOINTMENT_SLOT_TYPE_VALUES: set[PostOpticommAppointmentsBodyAppointmentSlotAppointmentSlotType] = { 'AM', 'PM',  }

def check_post_opticomm_appointments_body_appointment_slot_appointment_slot_type(value: str) -> PostOpticommAppointmentsBodyAppointmentSlotAppointmentSlotType:
    if value in POST_OPTICOMM_APPOINTMENTS_BODY_APPOINTMENT_SLOT_APPOINTMENT_SLOT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_APPOINTMENTS_BODY_APPOINTMENT_SLOT_APPOINTMENT_SLOT_TYPE_VALUES!r}")
