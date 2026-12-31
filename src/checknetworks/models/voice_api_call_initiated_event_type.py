from typing import Literal

VoiceApiCallInitiatedEventType = Literal['voice.call.initiated']

VOICE_API_CALL_INITIATED_EVENT_TYPE_VALUES: set[VoiceApiCallInitiatedEventType] = { 'voice.call.initiated',  }

def check_voice_api_call_initiated_event_type(value: str) -> VoiceApiCallInitiatedEventType:
    if value in VOICE_API_CALL_INITIATED_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_CALL_INITIATED_EVENT_TYPE_VALUES!r}")
