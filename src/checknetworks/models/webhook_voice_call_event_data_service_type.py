from typing import Literal

WebhookVoiceCallEventDataServiceType = Literal['voice']

WEBHOOK_VOICE_CALL_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookVoiceCallEventDataServiceType] = { 'voice',  }

def check_webhook_voice_call_event_data_service_type(value: str) -> WebhookVoiceCallEventDataServiceType:
    if value in WEBHOOK_VOICE_CALL_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_CALL_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
