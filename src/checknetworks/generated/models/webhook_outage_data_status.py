from typing import Literal

WebhookOutageDataStatus = Literal['open', 'resolved']

WEBHOOK_OUTAGE_DATA_STATUS_VALUES: set[WebhookOutageDataStatus] = { 'open', 'resolved',  }

def check_webhook_outage_data_status(value: str) -> WebhookOutageDataStatus:
    if value in WEBHOOK_OUTAGE_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_OUTAGE_DATA_STATUS_VALUES!r}")
