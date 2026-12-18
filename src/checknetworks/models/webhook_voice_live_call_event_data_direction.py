from typing import Literal

WebhookVoiceLiveCallEventDataDirection = Literal['inbound', 'outbound']

WEBHOOK_VOICE_LIVE_CALL_EVENT_DATA_DIRECTION_VALUES: set[WebhookVoiceLiveCallEventDataDirection] = { 'inbound', 'outbound',  }

def check_webhook_voice_live_call_event_data_direction(value: str) -> WebhookVoiceLiveCallEventDataDirection:
    if value in WEBHOOK_VOICE_LIVE_CALL_EVENT_DATA_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_VOICE_LIVE_CALL_EVENT_DATA_DIRECTION_VALUES!r}")
