from typing import Literal

WebhookSmsActivationEventDataStatus = Literal['active', 'declined', 'suspended']

WEBHOOK_SMS_ACTIVATION_EVENT_DATA_STATUS_VALUES: set[WebhookSmsActivationEventDataStatus] = { 'active', 'declined', 'suspended',  }

def check_webhook_sms_activation_event_data_status(value: str) -> WebhookSmsActivationEventDataStatus:
    if value in WEBHOOK_SMS_ACTIVATION_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SMS_ACTIVATION_EVENT_DATA_STATUS_VALUES!r}")
