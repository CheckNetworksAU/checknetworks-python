from typing import Literal

StartVoiceCallStreamBodyTracks = Literal['both', 'inbound', 'outbound']

START_VOICE_CALL_STREAM_BODY_TRACKS_VALUES: set[StartVoiceCallStreamBodyTracks] = { 'both', 'inbound', 'outbound',  }

def check_start_voice_call_stream_body_tracks(value: str) -> StartVoiceCallStreamBodyTracks:
    if value in START_VOICE_CALL_STREAM_BODY_TRACKS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {START_VOICE_CALL_STREAM_BODY_TRACKS_VALUES!r}")
