from typing import Literal

WebhookServiceDeliveryEventDataServiceType = Literal['data']

WEBHOOK_SERVICE_DELIVERY_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookServiceDeliveryEventDataServiceType] = { 'data',  }

def check_webhook_service_delivery_event_data_service_type(value: str) -> WebhookServiceDeliveryEventDataServiceType:
    if value in WEBHOOK_SERVICE_DELIVERY_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_DELIVERY_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
