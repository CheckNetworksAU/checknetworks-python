from typing import Literal

VoiceApiCallBridgedEventType = Literal['voice.call.bridged']

VOICE_API_CALL_BRIDGED_EVENT_TYPE_VALUES: set[VoiceApiCallBridgedEventType] = { 'voice.call.bridged',  }

def check_voice_api_call_bridged_event_type(value: str) -> VoiceApiCallBridgedEventType:
    if value in VOICE_API_CALL_BRIDGED_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_CALL_BRIDGED_EVENT_TYPE_VALUES!r}")
