from typing import Literal

VoiceRecordingDirectionType3Type1 = Literal['inbound', 'internal', 'outbound']

VOICE_RECORDING_DIRECTION_TYPE_3_TYPE_1_VALUES: set[VoiceRecordingDirectionType3Type1] = { 'inbound', 'internal', 'outbound',  }

def check_voice_recording_direction_type_3_type_1(value: str) -> VoiceRecordingDirectionType3Type1:
    if value in VOICE_RECORDING_DIRECTION_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_RECORDING_DIRECTION_TYPE_3_TYPE_1_VALUES!r}")
