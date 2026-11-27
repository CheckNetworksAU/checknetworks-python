from typing import Literal

WebhookDiagnosticCompletedEventDataStatus = Literal['Cancelled', 'Completed', 'Rejected']

WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_STATUS_VALUES: set[WebhookDiagnosticCompletedEventDataStatus] = { 'Cancelled', 'Completed', 'Rejected',  }

def check_webhook_diagnostic_completed_event_data_status(value: str) -> WebhookDiagnosticCompletedEventDataStatus:
    if value in WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_STATUS_VALUES!r}")
