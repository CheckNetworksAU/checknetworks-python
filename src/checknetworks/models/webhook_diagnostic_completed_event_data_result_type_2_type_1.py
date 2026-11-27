from typing import Literal

WebhookDiagnosticCompletedEventDataResultType2Type1 = Literal['Failed', 'Passed']

WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_RESULT_TYPE_2_TYPE_1_VALUES: set[WebhookDiagnosticCompletedEventDataResultType2Type1] = { 'Failed', 'Passed',  }

def check_webhook_diagnostic_completed_event_data_result_type_2_type_1(value: str) -> WebhookDiagnosticCompletedEventDataResultType2Type1:
    if value in WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_RESULT_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_DIAGNOSTIC_COMPLETED_EVENT_DATA_RESULT_TYPE_2_TYPE_1_VALUES!r}")
