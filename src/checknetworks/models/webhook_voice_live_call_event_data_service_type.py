from typing import Literal

WebhookVoiceLiveCallEventDataServiceType = Literal['voice']

WEBHOOK_VOICE_LIVE_CALL_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookVoiceLiveCallEventDataServiceType] = { 'voice',  }

def check_webhook_voice_live_call_event_data_service_type(value: str) -> WebhookVoiceLiveCallEventDataServiceType:
    if value in WEBHOOK_VOICE_LIVE_CALL_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_LIVE_CALL_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
