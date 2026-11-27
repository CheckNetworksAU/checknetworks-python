from typing import Literal

TimeSlotWithinTimeWindow = Literal['false', 'true']

TIME_SLOT_WITHIN_TIME_WINDOW_VALUES: set[TimeSlotWithinTimeWindow] = { 'false', 'true',  }

def check_time_slot_within_time_window(value: str) -> TimeSlotWithinTimeWindow:
    if value in TIME_SLOT_WITHIN_TIME_WINDOW_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TIME_SLOT_WITHIN_TIME_WINDOW_VALUES!r}")
