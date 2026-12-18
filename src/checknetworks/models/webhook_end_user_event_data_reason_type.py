from typing import Literal

WebhookEndUserEventDataReasonType = Literal['nonPayment', 'other']

WEBHOOK_END_USER_EVENT_DATA_REASON_TYPE_VALUES: set[WebhookEndUserEventDataReasonType] = { 'nonPayment', 'other',  }

def check_webhook_end_user_event_data_reason_type(value: str) -> WebhookEndUserEventDataReasonType:
    if value in WEBHOOK_END_USER_EVENT_DATA_REASON_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_EVENT_DATA_REASON_TYPE_VALUES!r}")
