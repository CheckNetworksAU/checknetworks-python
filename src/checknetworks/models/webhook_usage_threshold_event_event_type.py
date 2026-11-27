from typing import Literal

WebhookUsageThresholdEventEventType = Literal['usage.thresholdReached']

WEBHOOK_USAGE_THRESHOLD_EVENT_EVENT_TYPE_VALUES: set[WebhookUsageThresholdEventEventType] = { 'usage.thresholdReached',  }

def check_webhook_usage_threshold_event_event_type(value: str) -> WebhookUsageThresholdEventEventType:
    if value in WEBHOOK_USAGE_THRESHOLD_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_USAGE_THRESHOLD_EVENT_EVENT_TYPE_VALUES!r}")
