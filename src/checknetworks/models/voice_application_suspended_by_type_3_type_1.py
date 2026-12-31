from typing import Literal

VoiceApplicationSuspendedByType3Type1 = Literal['account', 'checkNetworks']

VOICE_APPLICATION_SUSPENDED_BY_TYPE_3_TYPE_1_VALUES: set[VoiceApplicationSuspendedByType3Type1] = { 'account', 'checkNetworks',  }

def check_voice_application_suspended_by_type_3_type_1(value: str) -> VoiceApplicationSuspendedByType3Type1:
    if value in VOICE_APPLICATION_SUSPENDED_BY_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_APPLICATION_SUSPENDED_BY_TYPE_3_TYPE_1_VALUES!r}")
