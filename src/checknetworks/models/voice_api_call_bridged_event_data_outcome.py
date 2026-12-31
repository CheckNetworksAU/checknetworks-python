from typing import Literal

VoiceApiCallBridgedEventDataOutcome = Literal['connected', 'ended', 'failed']

VOICE_API_CALL_BRIDGED_EVENT_DATA_OUTCOME_VALUES: set[VoiceApiCallBridgedEventDataOutcome] = { 'connected', 'ended', 'failed',  }

def check_voice_api_call_bridged_event_data_outcome(value: str) -> VoiceApiCallBridgedEventDataOutcome:
    if value in VOICE_API_CALL_BRIDGED_EVENT_DATA_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_CALL_BRIDGED_EVENT_DATA_OUTCOME_VALUES!r}")
