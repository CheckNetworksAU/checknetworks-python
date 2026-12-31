from typing import Literal

VoiceApiStreamStartedEventType = Literal['voice.call.stream.started']

VOICE_API_STREAM_STARTED_EVENT_TYPE_VALUES: set[VoiceApiStreamStartedEventType] = { 'voice.call.stream.started',  }

def check_voice_api_stream_started_event_type(value: str) -> VoiceApiStreamStartedEventType:
    if value in VOICE_API_STREAM_STARTED_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_STREAM_STARTED_EVENT_TYPE_VALUES!r}")
