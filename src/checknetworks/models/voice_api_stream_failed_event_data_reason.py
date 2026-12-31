from typing import Literal

VoiceApiStreamFailedEventDataReason = Literal['audio', 'capacity', 'closed', 'connect']

VOICE_API_STREAM_FAILED_EVENT_DATA_REASON_VALUES: set[VoiceApiStreamFailedEventDataReason] = { 'audio', 'capacity', 'closed', 'connect',  }

def check_voice_api_stream_failed_event_data_reason(value: str) -> VoiceApiStreamFailedEventDataReason:
    if value in VOICE_API_STREAM_FAILED_EVENT_DATA_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_STREAM_FAILED_EVENT_DATA_REASON_VALUES!r}")
