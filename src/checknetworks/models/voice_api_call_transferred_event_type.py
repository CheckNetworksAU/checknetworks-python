from typing import Literal

VoiceApiCallTransferredEventType = Literal['voice.call.transferred']

VOICE_API_CALL_TRANSFERRED_EVENT_TYPE_VALUES: set[VoiceApiCallTransferredEventType] = { 'voice.call.transferred',  }

def check_voice_api_call_transferred_event_type(value: str) -> VoiceApiCallTransferredEventType:
    if value in VOICE_API_CALL_TRANSFERRED_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_CALL_TRANSFERRED_EVENT_TYPE_VALUES!r}")
