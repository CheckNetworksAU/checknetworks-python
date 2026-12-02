from typing import Literal

WebhookOrderDelayedEventDataDelayedBy = Literal['carrier', 'wholesaler']

WEBHOOK_ORDER_DELAYED_EVENT_DATA_DELAYED_BY_VALUES: set[WebhookOrderDelayedEventDataDelayedBy] = { 'carrier', 'wholesaler',  }

def check_webhook_order_delayed_event_data_delayed_by(value: str) -> WebhookOrderDelayedEventDataDelayedBy:
    if value in WEBHOOK_ORDER_DELAYED_EVENT_DATA_DELAYED_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_DELAYED_EVENT_DATA_DELAYED_BY_VALUES!r}")
