from typing import Literal

VoiceApiStreamFailedEventType = Literal['voice.call.stream.failed']

VOICE_API_STREAM_FAILED_EVENT_TYPE_VALUES: set[VoiceApiStreamFailedEventType] = { 'voice.call.stream.failed',  }

def check_voice_api_stream_failed_event_type(value: str) -> VoiceApiStreamFailedEventType:
    if value in VOICE_API_STREAM_FAILED_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_STREAM_FAILED_EVENT_TYPE_VALUES!r}")
