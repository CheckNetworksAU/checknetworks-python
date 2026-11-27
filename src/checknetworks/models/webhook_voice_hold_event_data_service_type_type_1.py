from typing import Literal

WebhookVoiceHoldEventDataServiceTypeType1 = Literal['voice']

WEBHOOK_VOICE_HOLD_EVENT_DATA_SERVICE_TYPE_TYPE_1_VALUES: set[WebhookVoiceHoldEventDataServiceTypeType1] = { 'voice',  }

def check_webhook_voice_hold_event_data_service_type_type_1(value: str) -> WebhookVoiceHoldEventDataServiceTypeType1:
    if value in WEBHOOK_VOICE_HOLD_EVENT_DATA_SERVICE_TYPE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_HOLD_EVENT_DATA_SERVICE_TYPE_TYPE_1_VALUES!r}")
