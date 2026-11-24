from typing import Literal

WebhookServiceHealthReportReadyEventEventType = Literal['serviceHealth.reportReady']

WEBHOOK_SERVICE_HEALTH_REPORT_READY_EVENT_EVENT_TYPE_VALUES: set[WebhookServiceHealthReportReadyEventEventType] = { 'serviceHealth.reportReady',  }

def check_webhook_service_health_report_ready_event_event_type(value: str) -> WebhookServiceHealthReportReadyEventEventType:
    if value in WEBHOOK_SERVICE_HEALTH_REPORT_READY_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_HEALTH_REPORT_READY_EVENT_EVENT_TYPE_VALUES!r}")
