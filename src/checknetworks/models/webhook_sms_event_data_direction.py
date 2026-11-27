from typing import Literal

WebhookSmsEventDataDirection = Literal['inbound', 'outbound']

WEBHOOK_SMS_EVENT_DATA_DIRECTION_VALUES: set[WebhookSmsEventDataDirection] = { 'inbound', 'outbound',  }

def check_webhook_sms_event_data_direction(value: str) -> WebhookSmsEventDataDirection:
    if value in WEBHOOK_SMS_EVENT_DATA_DIRECTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SMS_EVENT_DATA_DIRECTION_VALUES!r}")
