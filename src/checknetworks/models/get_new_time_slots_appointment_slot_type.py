from typing import Literal

GetNewTimeSlotsAppointmentSlotType = Literal['AHA', 'AM', 'CA', 'PM']

GET_NEW_TIME_SLOTS_APPOINTMENT_SLOT_TYPE_VALUES: set[GetNewTimeSlotsAppointmentSlotType] = { 'AHA', 'AM', 'CA', 'PM',  }

def check_get_new_time_slots_appointment_slot_type(value: str) -> GetNewTimeSlotsAppointmentSlotType:
    if value in GET_NEW_TIME_SLOTS_APPOINTMENT_SLOT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_NEW_TIME_SLOTS_APPOINTMENT_SLOT_TYPE_VALUES!r}")
