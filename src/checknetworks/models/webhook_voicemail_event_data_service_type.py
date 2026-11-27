from typing import Literal

WebhookVoicemailEventDataServiceType = Literal['voice']

WEBHOOK_VOICEMAIL_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookVoicemailEventDataServiceType] = { 'voice',  }

def check_webhook_voicemail_event_data_service_type(value: str) -> WebhookVoicemailEventDataServiceType:
    if value in WEBHOOK_VOICEMAIL_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICEMAIL_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
