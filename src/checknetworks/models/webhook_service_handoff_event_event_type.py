from typing import Literal

WebhookServiceHandoffEventEventType = Literal['service.billingStarted', 'service.handoffPathChanged']

WEBHOOK_SERVICE_HANDOFF_EVENT_EVENT_TYPE_VALUES: set[WebhookServiceHandoffEventEventType] = { 'service.billingStarted', 'service.handoffPathChanged',  }

def check_webhook_service_handoff_event_event_type(value: str) -> WebhookServiceHandoffEventEventType:
    if value in WEBHOOK_SERVICE_HANDOFF_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_HANDOFF_EVENT_EVENT_TYPE_VALUES!r}")
