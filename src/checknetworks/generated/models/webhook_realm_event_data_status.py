from typing import Literal

WebhookRealmEventDataStatus = Literal['Approved', 'Rejected']

WEBHOOK_REALM_EVENT_DATA_STATUS_VALUES: set[WebhookRealmEventDataStatus] = { 'Approved', 'Rejected',  }

def check_webhook_realm_event_data_status(value: str) -> WebhookRealmEventDataStatus:
    if value in WEBHOOK_REALM_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_REALM_EVENT_DATA_STATUS_VALUES!r}")
