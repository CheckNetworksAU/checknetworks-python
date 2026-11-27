from typing import Literal

WebhookTransitBlackholeEventEventType = Literal['transit.blackhole.expired', 'transit.blackhole.placed', 'transit.blackhole.released']

WEBHOOK_TRANSIT_BLACKHOLE_EVENT_EVENT_TYPE_VALUES: set[WebhookTransitBlackholeEventEventType] = { 'transit.blackhole.expired', 'transit.blackhole.placed', 'transit.blackhole.released',  }

def check_webhook_transit_blackhole_event_event_type(value: str) -> WebhookTransitBlackholeEventEventType:
    if value in WEBHOOK_TRANSIT_BLACKHOLE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRANSIT_BLACKHOLE_EVENT_EVENT_TYPE_VALUES!r}")
