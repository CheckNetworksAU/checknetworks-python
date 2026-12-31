from typing import Literal

WebhookBtdMountingChangeEventDataMounting = Literal['Rack', 'Wall']

WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_DATA_MOUNTING_VALUES: set[WebhookBtdMountingChangeEventDataMounting] = { 'Rack', 'Wall',  }

def check_webhook_btd_mounting_change_event_data_mounting(value: str) -> WebhookBtdMountingChangeEventDataMounting:
    if value in WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_DATA_MOUNTING_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_DATA_MOUNTING_VALUES!r}")
