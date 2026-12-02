from typing import Literal

WebhookSmsSenderEventEventType = Literal['sms.senderApproved', 'sms.senderDeclined']

WEBHOOK_SMS_SENDER_EVENT_EVENT_TYPE_VALUES: set[WebhookSmsSenderEventEventType] = { 'sms.senderApproved', 'sms.senderDeclined',  }

def check_webhook_sms_sender_event_event_type(value: str) -> WebhookSmsSenderEventEventType:
    if value in WEBHOOK_SMS_SENDER_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SMS_SENDER_EVENT_EVENT_TYPE_VALUES!r}")
