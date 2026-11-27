from typing import Literal

PostOpticommAppointmentsBodyPriorityAssist = Literal['No', 'Yes']

POST_OPTICOMM_APPOINTMENTS_BODY_PRIORITY_ASSIST_VALUES: set[PostOpticommAppointmentsBodyPriorityAssist] = { 'No', 'Yes',  }

def check_post_opticomm_appointments_body_priority_assist(value: str) -> PostOpticommAppointmentsBodyPriorityAssist:
    if value in POST_OPTICOMM_APPOINTMENTS_BODY_PRIORITY_ASSIST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OPTICOMM_APPOINTMENTS_BODY_PRIORITY_ASSIST_VALUES!r}")
