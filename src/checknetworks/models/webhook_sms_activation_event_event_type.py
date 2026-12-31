from typing import Literal

WebhookSmsActivationEventEventType = Literal['sms.activation.decided']

WEBHOOK_SMS_ACTIVATION_EVENT_EVENT_TYPE_VALUES: set[WebhookSmsActivationEventEventType] = { 'sms.activation.decided',  }

def check_webhook_sms_activation_event_event_type(value: str) -> WebhookSmsActivationEventEventType:
    if value in WEBHOOK_SMS_ACTIVATION_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SMS_ACTIVATION_EVENT_EVENT_TYPE_VALUES!r}")
