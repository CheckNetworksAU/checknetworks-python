from typing import Literal

VoiceApiGatherEndedEventDataReason = Literal['completed', 'hangup', 'terminator', 'timeout']

VOICE_API_GATHER_ENDED_EVENT_DATA_REASON_VALUES: set[VoiceApiGatherEndedEventDataReason] = { 'completed', 'hangup', 'terminator', 'timeout',  }

def check_voice_api_gather_ended_event_data_reason(value: str) -> VoiceApiGatherEndedEventDataReason:
    if value in VOICE_API_GATHER_ENDED_EVENT_DATA_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_GATHER_ENDED_EVENT_DATA_REASON_VALUES!r}")
