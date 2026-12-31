from typing import Literal

VoiceApiCommandAcceptedStatus = Literal['accepted']

VOICE_API_COMMAND_ACCEPTED_STATUS_VALUES: set[VoiceApiCommandAcceptedStatus] = { 'accepted',  }

def check_voice_api_command_accepted_status(value: str) -> VoiceApiCommandAcceptedStatus:
    if value in VOICE_API_COMMAND_ACCEPTED_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_COMMAND_ACCEPTED_STATUS_VALUES!r}")
