from typing import Literal

WebhookServiceHealthReportReadyEventDataServiceType = Literal['data']

WEBHOOK_SERVICE_HEALTH_REPORT_READY_EVENT_DATA_SERVICE_TYPE_VALUES: set[WebhookServiceHealthReportReadyEventDataServiceType] = { 'data',  }

def check_webhook_service_health_report_ready_event_data_service_type(value: str) -> WebhookServiceHealthReportReadyEventDataServiceType:
    if value in WEBHOOK_SERVICE_HEALTH_REPORT_READY_EVENT_DATA_SERVICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_HEALTH_REPORT_READY_EVENT_DATA_SERVICE_TYPE_VALUES!r}")
