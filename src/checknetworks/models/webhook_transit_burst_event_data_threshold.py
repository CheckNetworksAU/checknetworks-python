from typing import Literal

WebhookTransitBurstEventDataThreshold = Literal['burstLimit', 'commit']

WEBHOOK_TRANSIT_BURST_EVENT_DATA_THRESHOLD_VALUES: set[WebhookTransitBurstEventDataThreshold] = { 'burstLimit', 'commit',  }

def check_webhook_transit_burst_event_data_threshold(value: str) -> WebhookTransitBurstEventDataThreshold:
    if value in WEBHOOK_TRANSIT_BURST_EVENT_DATA_THRESHOLD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRANSIT_BURST_EVENT_DATA_THRESHOLD_VALUES!r}")
