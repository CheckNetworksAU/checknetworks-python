from typing import Literal

WebhookOrderDelayedEventEventType = Literal['order.delayed']

WEBHOOK_ORDER_DELAYED_EVENT_EVENT_TYPE_VALUES: set[WebhookOrderDelayedEventEventType] = { 'order.delayed',  }

def check_webhook_order_delayed_event_event_type(value: str) -> WebhookOrderDelayedEventEventType:
    if value in WEBHOOK_ORDER_DELAYED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_DELAYED_EVENT_EVENT_TYPE_VALUES!r}")
