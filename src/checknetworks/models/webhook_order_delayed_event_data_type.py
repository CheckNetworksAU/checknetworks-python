from typing import Literal

WebhookOrderDelayedEventDataType = Literal['Connect', 'Disconnect', 'Modify']

WEBHOOK_ORDER_DELAYED_EVENT_DATA_TYPE_VALUES: set[WebhookOrderDelayedEventDataType] = { 'Connect', 'Disconnect', 'Modify',  }

def check_webhook_order_delayed_event_data_type(value: str) -> WebhookOrderDelayedEventDataType:
    if value in WEBHOOK_ORDER_DELAYED_EVENT_DATA_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_DELAYED_EVENT_DATA_TYPE_VALUES!r}")
