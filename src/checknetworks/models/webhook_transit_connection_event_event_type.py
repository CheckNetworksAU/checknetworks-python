from typing import Literal

WebhookTransitConnectionEventEventType = Literal['transit.linkDown', 'transit.linkUp', 'transit.sessionDown', 'transit.sessionUp']

WEBHOOK_TRANSIT_CONNECTION_EVENT_EVENT_TYPE_VALUES: set[WebhookTransitConnectionEventEventType] = { 'transit.linkDown', 'transit.linkUp', 'transit.sessionDown', 'transit.sessionUp',  }

def check_webhook_transit_connection_event_event_type(value: str) -> WebhookTransitConnectionEventEventType:
    if value in WEBHOOK_TRANSIT_CONNECTION_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRANSIT_CONNECTION_EVENT_EVENT_TYPE_VALUES!r}")
