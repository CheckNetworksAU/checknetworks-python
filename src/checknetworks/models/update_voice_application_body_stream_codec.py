from typing import Literal

UpdateVoiceApplicationBodyStreamCodec = Literal['L16', 'PCMU']

UPDATE_VOICE_APPLICATION_BODY_STREAM_CODEC_VALUES: set[UpdateVoiceApplicationBodyStreamCodec] = { 'L16', 'PCMU',  }

def check_update_voice_application_body_stream_codec(value: str) -> UpdateVoiceApplicationBodyStreamCodec:
    if value in UPDATE_VOICE_APPLICATION_BODY_STREAM_CODEC_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_VOICE_APPLICATION_BODY_STREAM_CODEC_VALUES!r}")
