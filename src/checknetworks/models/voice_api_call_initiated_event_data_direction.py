from typing import Literal

VoiceApiCallInitiatedEventDataDirection = Literal['inbound', 'outbound']

VOICE_API_CALL_INITIATED_EVENT_DATA_DIRECTION_VALUES: set[VoiceApiCallInitiatedEventDataDirection] = { 'inbound', 'outbound',  }

def check_voice_api_call_initiated_event_data_direction(value: str) -> VoiceApiCallInitiatedEventDataDirection:
    if value in VOICE_API_CALL_INITIATED_EVENT_DATA_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_CALL_INITIATED_EVENT_DATA_DIRECTION_VALUES!r}")
