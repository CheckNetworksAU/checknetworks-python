from typing import Literal

WebhookOutageDataType = Literal['major', 'significant_local']

WEBHOOK_OUTAGE_DATA_TYPE_VALUES: set[WebhookOutageDataType] = { 'major', 'significant_local',  }

def check_webhook_outage_data_type(value: str) -> WebhookOutageDataType:
    if value in WEBHOOK_OUTAGE_DATA_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_OUTAGE_DATA_TYPE_VALUES!r}")
