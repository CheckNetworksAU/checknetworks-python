from typing import Literal

VoiceApiStreamStoppedEventType = Literal['voice.call.stream.stopped']

VOICE_API_STREAM_STOPPED_EVENT_TYPE_VALUES: set[VoiceApiStreamStoppedEventType] = { 'voice.call.stream.stopped',  }

def check_voice_api_stream_stopped_event_type(value: str) -> VoiceApiStreamStoppedEventType:
    if value in VOICE_API_STREAM_STOPPED_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_STREAM_STOPPED_EVENT_TYPE_VALUES!r}")
