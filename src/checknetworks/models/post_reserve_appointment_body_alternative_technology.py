from typing import Literal

PostReserveAppointmentBodyAlternativeTechnology = Literal['Fibre']

POST_RESERVE_APPOINTMENT_BODY_ALTERNATIVE_TECHNOLOGY_VALUES: set[PostReserveAppointmentBodyAlternativeTechnology] = { 'Fibre',  }

def check_post_reserve_appointment_body_alternative_technology(value: str) -> PostReserveAppointmentBodyAlternativeTechnology:
    if value in POST_RESERVE_APPOINTMENT_BODY_ALTERNATIVE_TECHNOLOGY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_RESERVE_APPOINTMENT_BODY_ALTERNATIVE_TECHNOLOGY_VALUES!r}")
