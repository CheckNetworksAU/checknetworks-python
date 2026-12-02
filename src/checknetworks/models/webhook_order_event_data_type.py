from typing import Literal

WebhookOrderEventDataType = Literal['Connect', 'Disconnect', 'Modify']

WEBHOOK_ORDER_EVENT_DATA_TYPE_VALUES: set[WebhookOrderEventDataType] = { 'Connect', 'Disconnect', 'Modify',  }

def check_webhook_order_event_data_type(value: str) -> WebhookOrderEventDataType:
    if value in WEBHOOK_ORDER_EVENT_DATA_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_TYPE_VALUES!r}")
