from typing import Literal

WebhookDiagnosticCompletedEventDataServiceType = Literal['data']

WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookDiagnosticCompletedEventDataServiceType] = { 'data',  }

def check_webhook_diagnostic_completed_event_data_service_type(value: str) -> WebhookDiagnosticCompletedEventDataServiceType:
    if value in WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
