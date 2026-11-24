from typing import Literal

WebhookOrderDelayedEventDataNetwork = Literal['nbn', 'opticomm']

WEBHOOK_ORDER_DELAYED_EVENT_DATA_NETWORK_VALUES: set[WebhookOrderDelayedEventDataNetwork] = { 'nbn', 'opticomm',  }

def check_webhook_order_delayed_event_data_network(value: str) -> WebhookOrderDelayedEventDataNetwork:
    if value in WEBHOOK_ORDER_DELAYED_EVENT_DATA_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_DELAYED_EVENT_DATA_NETWORK_VALUES!r}")
