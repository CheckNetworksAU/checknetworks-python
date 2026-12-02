from typing import Literal

WebhookSmsSenderEventDataStatus = Literal['approved', 'rejected']

WEBHOOK_SMS_SENDER_EVENT_DATA_STATUS_VALUES: set[WebhookSmsSenderEventDataStatus] = { 'approved', 'rejected',  }

def check_webhook_sms_sender_event_data_status(value: str) -> WebhookSmsSenderEventDataStatus:
    if value in WEBHOOK_SMS_SENDER_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SMS_SENDER_EVENT_DATA_STATUS_VALUES!r}")
