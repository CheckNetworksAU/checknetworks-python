from typing import Literal

VoiceApiCallAnsweredEventType = Literal['voice.call.answered']

VOICE_API_CALL_ANSWERED_EVENT_TYPE_VALUES: set[VoiceApiCallAnsweredEventType] = { 'voice.call.answered',  }

def check_voice_api_call_answered_event_type(value: str) -> VoiceApiCallAnsweredEventType:
    if value in VOICE_API_CALL_ANSWERED_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_CALL_ANSWERED_EVENT_TYPE_VALUES!r}")
