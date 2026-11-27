from typing import Literal

WebhookDiagnosticCompletedEventDataNetwork = Literal['nbn', 'opticomm']

WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_NETWORK_VALUES: set[WebhookDiagnosticCompletedEventDataNetwork] = { 'nbn', 'opticomm',  }

def check_webhook_diagnostic_completed_event_data_network(value: str) -> WebhookDiagnosticCompletedEventDataNetwork:
    if value in WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_NETWORK_VALUES!r}")
