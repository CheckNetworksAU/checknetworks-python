from typing import Literal

VoiceApiStreamStoppedEventDataReason = Literal['hangup', 'requested', 'transfer']

VOICE_API_STREAM_STOPPED_EVENT_DATA_REASON_VALUES: set[VoiceApiStreamStoppedEventDataReason] = { 'hangup', 'requested', 'transfer',  }

def check_voice_api_stream_stopped_event_data_reason(value: str) -> VoiceApiStreamStoppedEventDataReason:
    if value in VOICE_API_STREAM_STOPPED_EVENT_DATA_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_STREAM_STOPPED_EVENT_DATA_REASON_VALUES!r}")
