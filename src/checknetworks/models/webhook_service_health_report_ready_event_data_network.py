from typing import Literal

WebhookServiceHealthReportReadyEventDataNetwork = Literal['nbn', 'opticomm']

WEBHOOK_SERVICE_HEALTH_REPORT_READY_EVENT_DATA_NETWORK_VALUES: set[WebhookServiceHealthReportReadyEventDataNetwork] = { 'nbn', 'opticomm',  }

def check_webhook_service_health_report_ready_event_data_network(value: str) -> WebhookServiceHealthReportReadyEventDataNetwork:
    if value in WEBHOOK_SERVICE_HEALTH_REPORT_READY_EVENT_DATA_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_HEALTH_REPORT_READY_EVENT_DATA_NETWORK_VALUES!r}")
