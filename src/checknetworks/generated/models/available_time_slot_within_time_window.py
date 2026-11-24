from typing import Literal

AvailableTimeSlotWithinTimeWindow = Literal['false', 'true']

AVAILABLE_TIME_SLOT_WITHIN_TIME_WINDOW_VALUES: set[AvailableTimeSlotWithinTimeWindow] = { 'false', 'true',  }

def check_available_time_slot_within_time_window(value: str) -> AvailableTimeSlotWithinTimeWindow:
    if value in AVAILABLE_TIME_SLOT_WITHIN_TIME_WINDOW_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {AVAILABLE_TIME_SLOT_WITHIN_TIME_WINDOW_VALUES!r}")
