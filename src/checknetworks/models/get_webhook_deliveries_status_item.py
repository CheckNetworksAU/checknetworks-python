from typing import Literal

GetWebhookDeliveriesStatusItem = Literal['dead', 'delivered', 'queued']

GET_WEBHOOK_DELIVERIES_STATUS_ITEM_VALUES: set[GetWebhookDeliveriesStatusItem] = { 'dead', 'delivered', 'queued',  }

def check_get_webhook_deliveries_status_item(value: str) -> GetWebhookDeliveriesStatusItem:
    if value in GET_WEBHOOK_DELIVERIES_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_WEBHOOK_DELIVERIES_STATUS_ITEM_VALUES!r}")
