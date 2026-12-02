from typing import Literal

WebhookOrderAwaitingEventDataType = Literal['Connect', 'Disconnect', 'Modify']

WEBHOOK_ORDER_AWAITING_EVENT_DATA_TYPE_VALUES: set[WebhookOrderAwaitingEventDataType] = { 'Connect', 'Disconnect', 'Modify',  }

def check_webhook_order_awaiting_event_data_type(value: str) -> WebhookOrderAwaitingEventDataType:
    if value in WEBHOOK_ORDER_AWAITING_EVENT_DATA_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_AWAITING_EVENT_DATA_TYPE_VALUES!r}")
