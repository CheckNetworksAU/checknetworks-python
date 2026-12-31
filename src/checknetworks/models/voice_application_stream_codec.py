from typing import Literal

VoiceApplicationStreamCodec = Literal['L16', 'PCMU']

VOICE_APPLICATION_STREAM_CODEC_VALUES: set[VoiceApplicationStreamCodec] = { 'L16', 'PCMU',  }

def check_voice_application_stream_codec(value: str) -> VoiceApplicationStreamCodec:
    if value in VOICE_APPLICATION_STREAM_CODEC_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_APPLICATION_STREAM_CODEC_VALUES!r}")
