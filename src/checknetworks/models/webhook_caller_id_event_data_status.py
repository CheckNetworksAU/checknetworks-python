from typing import Literal

WebhookCallerIdEventDataStatus = Literal['approved', 'rejected', 'revoked']

WEBHOOK_CALLER_ID_EVENT_DATA_STATUS_VALUES: set[WebhookCallerIdEventDataStatus] = { 'approved', 'rejected', 'revoked',  }

def check_webhook_caller_id_event_data_status(value: str) -> WebhookCallerIdEventDataStatus:
    if value in WEBHOOK_CALLER_ID_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_CALLER_ID_EVENT_DATA_STATUS_VALUES!r}")
