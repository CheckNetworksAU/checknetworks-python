from typing import Literal

WebhookOrderAwaitingEventEventType = Literal['order.appointmentRequired', 'order.ntdFull', 'order.provisioningRequired']

WEBHOOK_ORDER_AWAITING_EVENT_EVENT_TYPE_VALUES: set[WebhookOrderAwaitingEventEventType] = { 'order.appointmentRequired', 'order.ntdFull', 'order.provisioningRequired',  }

def check_webhook_order_awaiting_event_event_type(value: str) -> WebhookOrderAwaitingEventEventType:
    if value in WEBHOOK_ORDER_AWAITING_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_AWAITING_EVENT_EVENT_TYPE_VALUES!r}")
