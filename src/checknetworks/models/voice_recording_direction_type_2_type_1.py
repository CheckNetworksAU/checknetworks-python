from typing import Literal

VoiceRecordingDirectionType2Type1 = Literal['inbound', 'internal', 'outbound']

VOICE_RECORDING_DIRECTION_TYPE_2_TYPE_1_VALUES: set[VoiceRecordingDirectionType2Type1] = { 'inbound', 'internal', 'outbound',  }

def check_voice_recording_direction_type_2_type_1(value: str) -> VoiceRecordingDirectionType2Type1:
    if value in VOICE_RECORDING_DIRECTION_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_RECORDING_DIRECTION_TYPE_2_TYPE_1_VALUES!r}")
