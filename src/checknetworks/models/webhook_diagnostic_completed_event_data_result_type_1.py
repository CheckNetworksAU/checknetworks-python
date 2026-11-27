from typing import Literal

WebhookDiagnosticCompletedEventDataResultType1 = Literal['Failed', 'Passed']

WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_RESULT_TYPE_1_VALUES: set[WebhookDiagnosticCompletedEventDataResultType1] = { 'Failed', 'Passed',  }

def check_webhook_diagnostic_completed_event_data_result_type_1(value: str) -> WebhookDiagnosticCompletedEventDataResultType1:
    if value in WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_RESULT_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_RESULT_TYPE_1_VALUES!r}")
