from typing import Literal

VoiceApiGatherEndedEventType = Literal['voice.call.gather.ended']

VOICE_API_GATHER_ENDED_EVENT_TYPE_VALUES: set[VoiceApiGatherEndedEventType] = { 'voice.call.gather.ended',  }

def check_voice_api_gather_ended_event_type(value: str) -> VoiceApiGatherEndedEventType:
    if value in VOICE_API_GATHER_ENDED_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_GATHER_ENDED_EVENT_TYPE_VALUES!r}")
