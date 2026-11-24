from typing import Literal

GetOpticommTimeSlotsPriorityAssist = Literal['No', 'Yes']

GET_OPTICOMM_TIME_SLOTS_PRIORITY_ASSIST_VALUES: set[GetOpticommTimeSlotsPriorityAssist] = { 'No', 'Yes',  }

def check_get_opticomm_time_slots_priority_assist(value: str) -> GetOpticommTimeSlotsPriorityAssist:
    if value in GET_OPTICOMM_TIME_SLOTS_PRIORITY_ASSIST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OPTICOMM_TIME_SLOTS_PRIORITY_ASSIST_VALUES!r}")
