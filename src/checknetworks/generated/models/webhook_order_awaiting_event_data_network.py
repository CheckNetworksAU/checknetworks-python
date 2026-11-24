from typing import Literal

WebhookOrderAwaitingEventDataNetwork = Literal['nbn', 'opticomm']

WEBHOOK_ORDER_AWAITING_EVENT_DATA_NETWORK_VALUES: set[WebhookOrderAwaitingEventDataNetwork] = { 'nbn', 'opticomm',  }

def check_webhook_order_awaiting_event_data_network(value: str) -> WebhookOrderAwaitingEventDataNetwork:
    if value in WEBHOOK_ORDER_AWAITING_EVENT_DATA_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_AWAITING_EVENT_DATA_NETWORK_VALUES!r}")
