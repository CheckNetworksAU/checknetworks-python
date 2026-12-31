from typing import Literal

UpdateVoiceApplicationBodyStreamTracks = Literal['both', 'inbound', 'outbound']

UPDATE_VOICE_APPLICATION_BODY_STREAM_TRACKS_VALUES: set[UpdateVoiceApplicationBodyStreamTracks] = { 'both', 'inbound', 'outbound',  }

def check_update_voice_application_body_stream_tracks(value: str) -> UpdateVoiceApplicationBodyStreamTracks:
    if value in UPDATE_VOICE_APPLICATION_BODY_STREAM_TRACKS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_VOICE_APPLICATION_BODY_STREAM_TRACKS_VALUES!r}")
