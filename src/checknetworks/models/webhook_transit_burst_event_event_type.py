from typing import Literal

WebhookTransitBurstEventEventType = Literal['transit.burstThreshold']

WEBHOOK_TRANSIT_BURST_EVENT_EVENT_TYPE_VALUES: set[WebhookTransitBurstEventEventType] = { 'transit.burstThreshold',  }

def check_webhook_transit_burst_event_event_type(value: str) -> WebhookTransitBurstEventEventType:
    if value in WEBHOOK_TRANSIT_BURST_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRANSIT_BURST_EVENT_EVENT_TYPE_VALUES!r}")
