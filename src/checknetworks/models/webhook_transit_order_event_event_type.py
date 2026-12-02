from typing import Literal

WebhookTransitOrderEventEventType = Literal['transit.orderStatusChanged']

WEBHOOK_TRANSIT_ORDER_EVENT_EVENT_TYPE_VALUES: set[WebhookTransitOrderEventEventType] = { 'transit.orderStatusChanged',  }

def check_webhook_transit_order_event_event_type(value: str) -> WebhookTransitOrderEventEventType:
    if value in WEBHOOK_TRANSIT_ORDER_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRANSIT_ORDER_EVENT_EVENT_TYPE_VALUES!r}")
