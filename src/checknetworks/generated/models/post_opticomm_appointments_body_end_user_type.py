from typing import Literal

PostOpticommAppointmentsBodyEndUserType = Literal['Business', 'Residential']

POST_OPTICOMM_APPOINTMENTS_BODY_END_USER_TYPE_VALUES: set[PostOpticommAppointmentsBodyEndUserType] = { 'Business', 'Residential',  }

def check_post_opticomm_appointments_body_end_user_type(value: str) -> PostOpticommAppointmentsBodyEndUserType:
    if value in POST_OPTICOMM_APPOINTMENTS_BODY_END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_APPOINTMENTS_BODY_END_USER_TYPE_VALUES!r}")
