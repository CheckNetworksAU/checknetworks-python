from typing import Literal

WebhookUsageAlertEventEventType = Literal['usageAlert.triggered']

WEBHOOK_USAGE_ALERT_EVENT_EVENT_TYPE_VALUES: set[WebhookUsageAlertEventEventType] = { 'usageAlert.triggered',  }

def check_webhook_usage_alert_event_event_type(value: str) -> WebhookUsageAlertEventEventType:
    if value in WEBHOOK_USAGE_ALERT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_USAGE_ALERT_EVENT_EVENT_TYPE_VALUES!r}")
