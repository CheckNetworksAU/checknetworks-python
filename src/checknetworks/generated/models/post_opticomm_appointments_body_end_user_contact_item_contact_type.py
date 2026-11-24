from typing import Literal

PostOpticommAppointmentsBodyEndUserContactItemContactType = Literal['Primary Contact', 'Secondary Contact']

POST_OPTICOMM_APPOINTMENTS_BODY_END_USER_CONTACT_ITEM_CONTACT_TYPE_VALUES: set[PostOpticommAppointmentsBodyEndUserContactItemContactType] = { 'Primary Contact', 'Secondary Contact',  }

def check_post_opticomm_appointments_body_end_user_contact_item_contact_type(value: str) -> PostOpticommAppointmentsBodyEndUserContactItemContactType:
    if value in POST_OPTICOMM_APPOINTMENTS_BODY_END_USER_CONTACT_ITEM_CONTACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_APPOINTMENTS_BODY_END_USER_CONTACT_ITEM_CONTACT_TYPE_VALUES!r}")
