from typing import Literal

VoiceRecordingDirectionType1 = Literal['inbound', 'internal', 'outbound']

VOICE_RECORDING_DIRECTION_TYPE_1_VALUES: set[VoiceRecordingDirectionType1] = { 'inbound', 'internal', 'outbound',  }

def check_voice_recording_direction_type_1(value: str) -> VoiceRecordingDirectionType1:
    if value in VOICE_RECORDING_DIRECTION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_RECORDING_DIRECTION_TYPE_1_VALUES!r}")
