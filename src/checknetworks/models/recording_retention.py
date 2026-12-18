from typing import Literal

RecordingRetention = Literal['1y', '2y', '7y', 'standard']

RECORDING_RETENTION_VALUES: set[RecordingRetention] = { '1y', '2y', '7y', 'standard',  }

def check_recording_retention(value: str) -> RecordingRetention:
    if value in RECORDING_RETENTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORDING_RETENTION_VALUES!r}")
