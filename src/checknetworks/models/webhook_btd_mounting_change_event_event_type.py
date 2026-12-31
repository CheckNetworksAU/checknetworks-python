from typing import Literal

WebhookBtdMountingChangeEventEventType = Literal['order.btdMountingChanged', 'order.btdMountingChangeRefused']

WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_EVENT_TYPE_VALUES: set[WebhookBtdMountingChangeEventEventType] = { 'order.btdMountingChanged', 'order.btdMountingChangeRefused',  }

def check_webhook_btd_mounting_change_event_event_type(value: str) -> WebhookBtdMountingChangeEventEventType:
    if value in WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BTD_MOUNTING_CHANGE_EVENT_EVENT_TYPE_VALUES!r}")
