from typing import Literal

WebhookOrderDelayedEventDataOrderType = Literal['data']

WEBHOOK_ORDER_DELAYED_EVENT_DATA_ORDER_TYPE_VALUES: set[WebhookOrderDelayedEventDataOrderType] = { 'data',  }

def check_webhook_order_delayed_event_data_order_type(value: str) -> WebhookOrderDelayedEventDataOrderType:
    if value in WEBHOOK_ORDER_DELAYED_EVENT_DATA_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_DELAYED_EVENT_DATA_ORDER_TYPE_VALUES!r}")
