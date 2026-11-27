from typing import Literal

ListCallRecordingsDirection = Literal['inbound', 'internal', 'outbound']

LIST_CALL_RECORDINGS_DIRECTION_VALUES: set[ListCallRecordingsDirection] = { 'inbound', 'internal', 'outbound',  }

def check_list_call_recordings_direction(value: str) -> ListCallRecordingsDirection:
    if value in LIST_CALL_RECORDINGS_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CALL_RECORDINGS_DIRECTION_VALUES!r}")
