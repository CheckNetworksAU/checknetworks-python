from typing import Literal

GetOpticommTimeSlotsAppointmentSlotType = Literal['AM', 'PM']

GET_OPTICOMM_TIME_SLOTS_APPOINTMENT_SLOT_TYPE_VALUES: set[GetOpticommTimeSlotsAppointmentSlotType] = { 'AM', 'PM',  }

def check_get_opticomm_time_slots_appointment_slot_type(value: str) -> GetOpticommTimeSlotsAppointmentSlotType:
    if value in GET_OPTICOMM_TIME_SLOTS_APPOINTMENT_SLOT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OPTICOMM_TIME_SLOTS_APPOINTMENT_SLOT_TYPE_VALUES!r}")
