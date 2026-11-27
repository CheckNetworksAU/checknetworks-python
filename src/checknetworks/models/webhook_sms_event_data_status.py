from typing import Literal

WebhookSmsEventDataStatus = Literal['delivered', 'failed', 'pending']

WEBHOOK_SMS_EVENT_DATA_STATUS_VALUES: set[WebhookSmsEventDataStatus] = { 'delivered', 'failed', 'pending',  }

def check_webhook_sms_event_data_status(value: str) -> WebhookSmsEventDataStatus:
    if value in WEBHOOK_SMS_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SMS_EVENT_DATA_STATUS_VALUES!r}")
