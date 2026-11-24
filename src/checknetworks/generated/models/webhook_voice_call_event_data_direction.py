from typing import Literal

WebhookVoiceCallEventDataDirection = Literal['inbound', 'outbound']

WEBHOOK_VOICE_CALL_EVENT_DATA_DIRECTION_VALUES: set[WebhookVoiceCallEventDataDirection] = { 'inbound', 'outbound',  }

def check_webhook_voice_call_event_data_direction(value: str) -> WebhookVoiceCallEventDataDirection:
    if value in WEBHOOK_VOICE_CALL_EVENT_DATA_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_CALL_EVENT_DATA_DIRECTION_VALUES!r}")
