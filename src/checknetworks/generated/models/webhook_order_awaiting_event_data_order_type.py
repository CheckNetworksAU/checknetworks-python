from typing import Literal

WebhookOrderAwaitingEventDataOrderType = Literal['data']

WEBHOOK_ORDER_AWAITING_EVENT_DATA_ORDER_TYPE_VALUES: set[WebhookOrderAwaitingEventDataOrderType] = { 'data',  }

def check_webhook_order_awaiting_event_data_order_type(value: str) -> WebhookOrderAwaitingEventDataOrderType:
    if value in WEBHOOK_ORDER_AWAITING_EVENT_DATA_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_AWAITING_EVENT_DATA_ORDER_TYPE_VALUES!r}")
