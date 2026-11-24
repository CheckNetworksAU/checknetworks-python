from typing import Literal

GetOpticommTimeSlotsEndUserType = Literal['Business', 'Residential']

GET_OPTICOMM_TIME_SLOTS_END_USER_TYPE_VALUES: set[GetOpticommTimeSlotsEndUserType] = { 'Business', 'Residential',  }

def check_get_opticomm_time_slots_end_user_type(value: str) -> GetOpticommTimeSlotsEndUserType:
    if value in GET_OPTICOMM_TIME_SLOTS_END_USER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OPTICOMM_TIME_SLOTS_END_USER_TYPE_VALUES!r}")
