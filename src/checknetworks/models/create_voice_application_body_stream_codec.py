from typing import Literal

CreateVoiceApplicationBodyStreamCodec = Literal['L16', 'PCMU']

CREATE_VOICE_APPLICATION_BODY_STREAM_CODEC_VALUES: set[CreateVoiceApplicationBodyStreamCodec] = { 'L16', 'PCMU',  }

def check_create_voice_application_body_stream_codec(value: str) -> CreateVoiceApplicationBodyStreamCodec:
    if value in CREATE_VOICE_APPLICATION_BODY_STREAM_CODEC_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_VOICE_APPLICATION_BODY_STREAM_CODEC_VALUES!r}")
