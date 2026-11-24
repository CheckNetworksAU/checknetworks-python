from typing import Literal

AppointmentPriorityAssist = Literal['No', 'Yes']

APPOINTMENT_PRIORITY_ASSIST_VALUES: set[AppointmentPriorityAssist] = { 'No', 'Yes',  }

def check_appointment_priority_assist(value: str) -> AppointmentPriorityAssist:
    if value in APPOINTMENT_PRIORITY_ASSIST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {APPOINTMENT_PRIORITY_ASSIST_VALUES!r}")
