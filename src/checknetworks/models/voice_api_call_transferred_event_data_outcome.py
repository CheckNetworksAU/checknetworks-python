from typing import Literal

VoiceApiCallTransferredEventDataOutcome = Literal['connected', 'ended', 'failed']

VOICE_API_CALL_TRANSFERRED_EVENT_DATA_OUTCOME_VALUES: set[VoiceApiCallTransferredEventDataOutcome] = { 'connected', 'ended', 'failed',  }

def check_voice_api_call_transferred_event_data_outcome(value: str) -> VoiceApiCallTransferredEventDataOutcome:
    if value in VOICE_API_CALL_TRANSFERRED_EVENT_DATA_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {VOICE_API_CALL_TRANSFERRED_EVENT_DATA_OUTCOME_VALUES!r}")
