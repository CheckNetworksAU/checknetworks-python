from typing import Literal

WebhookPriceRiseEventDataChangesItemServicesItemServiceType = Literal['data', 'other', 'voice']

WEBHOOK_PRICE_RISE_EVENT_DATA_CHANGES_ITEM_SERVICES_ITEM_SERVICE_TYPE_VALUES: set[WebhookPriceRiseEventDataChangesItemServicesItemServiceType] = { 'data', 'other', 'voice',  }

def check_webhook_price_rise_event_data_changes_item_services_item_service_type(value: str) -> WebhookPriceRiseEventDataChangesItemServicesItemServiceType:
    if value in WEBHOOK_PRICE_RISE_EVENT_DATA_CHANGES_ITEM_SERVICES_ITEM_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_PRICE_RISE_EVENT_DATA_CHANGES_ITEM_SERVICES_ITEM_SERVICE_TYPE_VALUES!r}")
