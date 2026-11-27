from typing import Literal

WebhookVoiceHoldEventDataServiceTypeType2Type1 = Literal['voice']

WEBHOOK_VOICE_HOLD_EVENT_DATA_SERVICE_TYPE_TYPE_2_TYPE_1_VALUES: set[WebhookVoiceHoldEventDataServiceTypeType2Type1] = { 'voice',  }

def check_webhook_voice_hold_event_data_service_type_type_2_type_1(value: str) -> WebhookVoiceHoldEventDataServiceTypeType2Type1:
    if value in WEBHOOK_VOICE_HOLD_EVENT_DATA_SERVICE_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_HOLD_EVENT_DATA_SERVICE_TYPE_TYPE_2_TYPE_1_VALUES!r}")
