from typing import Literal

AppointmentHistoryItemType = Literal['BOOKED', 'CANCELLATION', 'CANCELLED', 'COMPLETED', 'CONTACT UPDATED', 'INCOMPLETE', 'NBN INVESTIGATION REQUIRED', 'RESCHEDULE REQUIRED', 'RESCHEDULED', 'RESERVED', 'TECH ON SITE']

APPOINTMENT_HISTORY_ITEM_TYPE_VALUES: set[AppointmentHistoryItemType] = { 'BOOKED', 'CANCELLATION', 'CANCELLED', 'COMPLETED', 'CONTACT UPDATED', 'INCOMPLETE', 'NBN INVESTIGATION REQUIRED', 'RESCHEDULE REQUIRED', 'RESCHEDULED', 'RESERVED', 'TECH ON SITE',  }

def check_appointment_history_item_type(value: str) -> AppointmentHistoryItemType:
    if value in APPOINTMENT_HISTORY_ITEM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {APPOINTMENT_HISTORY_ITEM_TYPE_VALUES!r}")
