from typing import Literal

PostReserveAppointmentBodyEndUserType = Literal['Business', 'Residential']

POST_RESERVE_APPOINTMENT_BODY_END_USER_TYPE_VALUES: set[PostReserveAppointmentBodyEndUserType] = { 'Business', 'Residential',  }

def check_post_reserve_appointment_body_end_user_type(value: str) -> PostReserveAppointmentBodyEndUserType:
    if value in POST_RESERVE_APPOINTMENT_BODY_END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_RESERVE_APPOINTMENT_BODY_END_USER_TYPE_VALUES!r}")
