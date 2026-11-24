from typing import Literal

CreateColocationRemoteHandsBodyPriority = Literal['high', 'low', 'normal', 'urgent']

CREATE_COLOCATION_REMOTE_HANDS_BODY_PRIORITY_VALUES: set[CreateColocationRemoteHandsBodyPriority] = { 'high', 'low', 'normal', 'urgent',  }

def check_create_colocation_remote_hands_body_priority(value: str) -> CreateColocationRemoteHandsBodyPriority:
    if value in CREATE_COLOCATION_REMOTE_HANDS_BODY_PRIORITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_COLOCATION_REMOTE_HANDS_BODY_PRIORITY_VALUES!r}")
