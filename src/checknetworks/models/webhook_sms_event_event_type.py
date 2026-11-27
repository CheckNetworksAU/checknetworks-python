from typing import Literal

WebhookSmsEventEventType = Literal['sms.delivered', 'sms.failed', 'sms.received']

WEBHOOK_SMS_EVENT_EVENT_TYPE_VALUES: set[WebhookSmsEventEventType] = { 'sms.delivered', 'sms.failed', 'sms.received',  }

def check_webhook_sms_event_event_type(value: str) -> WebhookSmsEventEventType:
    if value in WEBHOOK_SMS_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SMS_EVENT_EVENT_TYPE_VALUES!r}")
