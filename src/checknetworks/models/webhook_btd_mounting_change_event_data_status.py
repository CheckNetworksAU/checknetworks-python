from typing import Literal

WebhookBtdMountingChangeEventDataStatus = Literal['Done', 'Refused']

WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_DATA_STATUS_VALUES: set[WebhookBtdMountingChangeEventDataStatus] = { 'Done', 'Refused',  }

def check_webhook_btd_mounting_change_event_data_status(value: str) -> WebhookBtdMountingChangeEventDataStatus:
    if value in WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_DATA_STATUS_VALUES!r}")
