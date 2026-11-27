from typing import Literal

PostReserveAppointmentBodyEndUserContactType = Literal['Primary Contact', 'Secondary Contact']

POST_RESERVE_APPOINTMENT_BODY_END_USER_CONTACT_TYPE_VALUES: set[PostReserveAppointmentBodyEndUserContactType] = { 'Primary Contact', 'Secondary Contact',  }

def check_post_reserve_appointment_body_end_user_contact_type(value: str) -> PostReserveAppointmentBodyEndUserContactType:
    if value in POST_RESERVE_APPOINTMENT_BODY_END_USER_CONTACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_RESERVE_APPOINTMENT_BODY_END_USER_CONTACT_TYPE_VALUES!r}")
