from typing import Literal

VoiceApiPlaybackEndedEventDataReason = Literal['completed', 'failed', 'hangup', 'stopped']

VOICE_API_PLAYBACK_ENDED_EVENT_DATA_REASON_VALUES: set[VoiceApiPlaybackEndedEventDataReason] = { 'completed', 'failed', 'hangup', 'stopped',  }

def check_voice_api_playback_ended_event_data_reason(value: str) -> VoiceApiPlaybackEndedEventDataReason:
    if value in VOICE_API_PLAYBACK_ENDED_EVENT_DATA_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_PLAYBACK_ENDED_EVENT_DATA_REASON_VALUES!r}")
