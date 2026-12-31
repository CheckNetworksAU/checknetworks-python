from typing import Literal

VoiceApiCallHangupEventDataBy = Literal['application', 'caller', 'platform']

VOICE_API_CALL_HANGUP_EVENT_DATA_BY_VALUES: set[VoiceApiCallHangupEventDataBy] = { 'application', 'caller', 'platform',  }

def check_voice_api_call_hangup_event_data_by(value: str) -> VoiceApiCallHangupEventDataBy:
    if value in VOICE_API_CALL_HANGUP_EVENT_DATA_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_CALL_HANGUP_EVENT_DATA_BY_VALUES!r}")
