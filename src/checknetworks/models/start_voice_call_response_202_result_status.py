from typing import Literal

StartVoiceCallResponse202ResultStatus = Literal['accepted']

START_VOICE_CALL_RESPONSE_202_RESULT_STATUS_VALUES: set[StartVoiceCallResponse202ResultStatus] = { 'accepted',  }

def check_start_voice_call_response_202_result_status(value: str) -> StartVoiceCallResponse202ResultStatus:
    if value in START_VOICE_CALL_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {START_VOICE_CALL_RESPONSE_202_RESULT_STATUS_VALUES!r}")
