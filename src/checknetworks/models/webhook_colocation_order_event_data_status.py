from typing import Literal

WebhookColocationOrderEventDataStatus = Literal['cancelled', 'fulfilled', 'submitted']

WEBHOOK_COLOCATION_ORDER_EVENT_DATA_STATUS_VALUES: set[WebhookColocationOrderEventDataStatus] = { 'cancelled', 'fulfilled', 'submitted',  }

def check_webhook_colocation_order_event_data_status(value: str) -> WebhookColocationOrderEventDataStatus:
    if value in WEBHOOK_COLOCATION_ORDER_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_COLOCATION_ORDER_EVENT_DATA_STATUS_VALUES!r}")
