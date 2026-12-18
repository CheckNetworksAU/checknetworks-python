from typing import Literal

WebhookVoiceEmergencyCallEventDataServiceType = Literal['voice']

WEBHOOK_VOICE_EMERGENCY_CALL_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookVoiceEmergencyCallEventDataServiceType] = { 'voice',  }

def check_webhook_voice_emergency_call_event_data_service_type(value: str) -> WebhookVoiceEmergencyCallEventDataServiceType:
    if value in WEBHOOK_VOICE_EMERGENCY_CALL_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_EMERGENCY_CALL_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
