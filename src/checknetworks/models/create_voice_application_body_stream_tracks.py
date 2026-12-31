from typing import Literal

CreateVoiceApplicationBodyStreamTracks = Literal['both', 'inbound', 'outbound']

CREATE_VOICE_APPLICATION_BODY_STREAM_TRACKS_VALUES: set[CreateVoiceApplicationBodyStreamTracks] = { 'both', 'inbound', 'outbound',  }

def check_create_voice_application_body_stream_tracks(value: str) -> CreateVoiceApplicationBodyStreamTracks:
    if value in CREATE_VOICE_APPLICATION_BODY_STREAM_TRACKS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_VOICE_APPLICATION_BODY_STREAM_TRACKS_VALUES!r}")
