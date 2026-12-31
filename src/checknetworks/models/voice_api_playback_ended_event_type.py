from typing import Literal

VoiceApiPlaybackEndedEventType = Literal['voice.call.playback.ended']

VOICE_API_PLAYBACK_ENDED_EVENT_TYPE_VALUES: set[VoiceApiPlaybackEndedEventType] = { 'voice.call.playback.ended',  }

def check_voice_api_playback_ended_event_type(value: str) -> VoiceApiPlaybackEndedEventType:
    if value in VOICE_API_PLAYBACK_ENDED_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_PLAYBACK_ENDED_EVENT_TYPE_VALUES!r}")
