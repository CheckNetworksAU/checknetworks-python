from typing import Literal

WebhookAccountEventDataStatus = Literal['Active', 'Suspended']

WEBHOOK_ACCOUNT_EVENT_DATA_STATUS_VALUES: set[WebhookAccountEventDataStatus] = { 'Active', 'Suspended',  }

def check_webhook_account_event_data_status(value: str) -> WebhookAccountEventDataStatus:
    if value in WEBHOOK_ACCOUNT_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ACCOUNT_EVENT_DATA_STATUS_VALUES!r}")
