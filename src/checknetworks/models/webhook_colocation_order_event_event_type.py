from typing import Literal

WebhookColocationOrderEventEventType = Literal['colocation.orderStatusChanged']

WEBHOOK_COLOCATION_ORDER_EVENT_EVENT_TYPE_VALUES: set[WebhookColocationOrderEventEventType] = { 'colocation.orderStatusChanged',  }

def check_webhook_colocation_order_event_event_type(value: str) -> WebhookColocationOrderEventEventType:
    if value in WEBHOOK_COLOCATION_ORDER_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_COLOCATION_ORDER_EVENT_EVENT_TYPE_VALUES!r}")
