from typing import Literal

VoiceApplicationStatus = Literal['active', 'cancelled', 'suspended']

VOICE_APPLICATION_STATUS_VALUES: set[VoiceApplicationStatus] = { 'active', 'cancelled', 'suspended',  }

def check_voice_application_status(value: str) -> VoiceApplicationStatus:
    if value in VOICE_APPLICATION_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_APPLICATION_STATUS_VALUES!r}")
