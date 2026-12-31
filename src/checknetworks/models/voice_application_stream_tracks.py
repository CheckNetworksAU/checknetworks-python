from typing import Literal

VoiceApplicationStreamTracks = Literal['both', 'inbound', 'outbound']

VOICE_APPLICATION_STREAM_TRACKS_VALUES: set[VoiceApplicationStreamTracks] = { 'both', 'inbound', 'outbound',  }

def check_voice_application_stream_tracks(value: str) -> VoiceApplicationStreamTracks:
    if value in VOICE_APPLICATION_STREAM_TRACKS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_APPLICATION_STREAM_TRACKS_VALUES!r}")
