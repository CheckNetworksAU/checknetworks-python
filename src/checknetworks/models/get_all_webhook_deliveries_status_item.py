from typing import Literal

GetAllWebhookDeliveriesStatusItem = Literal['dead', 'delivered', 'queued']

GET_ALL_WEBHOOK_DELIVERIES_STATUS_ITEM_VALUES: set[GetAllWebhookDeliveriesStatusItem] = { 'dead', 'delivered', 'queued',  }

def check_get_all_webhook_deliveries_status_item(value: str) -> GetAllWebhookDeliveriesStatusItem:
    if value in GET_ALL_WEBHOOK_DELIVERIES_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_ALL_WEBHOOK_DELIVERIES_STATUS_ITEM_VALUES!r}")
