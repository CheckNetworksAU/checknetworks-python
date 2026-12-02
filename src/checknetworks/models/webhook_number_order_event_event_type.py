from typing import Literal

WebhookNumberOrderEventEventType = Literal['number.orderCompleted', 'number.orderFailed']

WEBHOOK_NUMBER_ORDER_EVENT_EVENT_TYPE_VALUES: set[WebhookNumberOrderEventEventType] = { 'number.orderCompleted', 'number.orderFailed',  }

def check_webhook_number_order_event_event_type(value: str) -> WebhookNumberOrderEventEventType:
    if value in WEBHOOK_NUMBER_ORDER_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_NUMBER_ORDER_EVENT_EVENT_TYPE_VALUES!r}")
