from typing import Literal

WebhookServiceDeliveryEventEventType = Literal['service.deliveryChanged']

WEBHOOK_SERVICE_DELIVERY_EVENT_EVENT_TYPE_VALUES: set[WebhookServiceDeliveryEventEventType] = { 'service.deliveryChanged',  }

def check_webhook_service_delivery_event_event_type(value: str) -> WebhookServiceDeliveryEventEventType:
    if value in WEBHOOK_SERVICE_DELIVERY_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_DELIVERY_EVENT_EVENT_TYPE_VALUES!r}")
