from typing import Literal

WebhookDegradationDataStatus = Literal['open', 'resolved']

WEBHOOK_DEGRADATION_DATA_STATUS_VALUES: set[WebhookDegradationDataStatus] = { 'open', 'resolved',  }

def check_webhook_degradation_data_status(value: str) -> WebhookDegradationDataStatus:
    if value in WEBHOOK_DEGRADATION_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DEGRADATION_DATA_STATUS_VALUES!r}")
