from typing import Literal

PostReserveAppointmentBodyAppointmentSlotType = Literal['AHA', 'AM', 'CA', 'PM']

POST_RESERVE_APPOINTMENT_BODY_APPOINTMENT_SLOT_TYPE_VALUES: set[PostReserveAppointmentBodyAppointmentSlotType] = { 'AHA', 'AM', 'CA', 'PM',  }

def check_post_reserve_appointment_body_appointment_slot_type(value: str) -> PostReserveAppointmentBodyAppointmentSlotType:
    if value in POST_RESERVE_APPOINTMENT_BODY_APPOINTMENT_SLOT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_RESERVE_APPOINTMENT_BODY_APPOINTMENT_SLOT_TYPE_VALUES!r}")
