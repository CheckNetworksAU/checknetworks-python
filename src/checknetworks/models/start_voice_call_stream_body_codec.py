from typing import Literal

StartVoiceCallStreamBodyCodec = Literal['L16', 'PCMU']

START_VOICE_CALL_STREAM_BODY_CODEC_VALUES: set[StartVoiceCallStreamBodyCodec] = { 'L16', 'PCMU',  }

def check_start_voice_call_stream_body_codec(value: str) -> StartVoiceCallStreamBodyCodec:
    if value in START_VOICE_CALL_STREAM_BODY_CODEC_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {START_VOICE_CALL_STREAM_BODY_CODEC_VALUES!r}")
