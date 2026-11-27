from typing import Literal

WebhookDiagnosticCompletedEventEventType = Literal['diagnostic.completed']

WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_EVENT_TYPE_VALUES: set[WebhookDiagnosticCompletedEventEventType] = { 'diagnostic.completed',  }

def check_webhook_diagnostic_completed_event_event_type(value: str) -> WebhookDiagnosticCompletedEventEventType:
    if value in WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_EVENT_TYPE_VALUES!r}")
