from typing import Literal

WebhookOrderEventDataOrderType = Literal['data', 'enterpriseEthernet', 'numberPort']

WEBHOOK_ORDER_EVENT_DATA_ORDER_TYPE_VALUES: set[WebhookOrderEventDataOrderType] = { 'data', 'enterpriseEthernet', 'numberPort',  }

def check_webhook_order_event_data_order_type(value: str) -> WebhookOrderEventDataOrderType:
    if value in WEBHOOK_ORDER_EVENT_DATA_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_ORDER_TYPE_VALUES!r}")
