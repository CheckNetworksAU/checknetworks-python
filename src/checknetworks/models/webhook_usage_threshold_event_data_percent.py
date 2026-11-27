from typing import Literal

WebhookUsageThresholdEventDataPercent = Literal[50, 85, 100]

WEBHOOK_USAGE_THRESHOLD_EVENT_DATA_PERCENT_VALUES: set[WebhookUsageThresholdEventDataPercent] = { 50, 85, 100,  }

def check_webhook_usage_threshold_event_data_percent(value: int) -> WebhookUsageThresholdEventDataPercent:
    if value in WEBHOOK_USAGE_THRESHOLD_EVENT_DATA_PERCENT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_USAGE_THRESHOLD_EVENT_DATA_PERCENT_VALUES!r}")
