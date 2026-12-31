from typing import Literal

VoiceApiCallHangupEventType = Literal['voice.call.hangup']

VOICE_API_CALL_HANGUP_EVENT_TYPE_VALUES: set[VoiceApiCallHangupEventType] = { 'voice.call.hangup',  }

def check_voice_api_call_hangup_event_type(value: str) -> VoiceApiCallHangupEventType:
    if value in VOICE_API_CALL_HANGUP_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_CALL_HANGUP_EVENT_TYPE_VALUES!r}")
