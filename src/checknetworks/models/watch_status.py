from typing import Literal

WatchStatus = Literal['active', 'disabled']

WATCH_STATUS_VALUES: set[WatchStatus] = { 'active', 'disabled',  }

def check_watch_status(value: str) -> WatchStatus:
    if value in WATCH_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WATCH_STATUS_VALUES!r}")
