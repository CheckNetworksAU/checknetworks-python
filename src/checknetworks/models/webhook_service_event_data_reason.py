from typing import Literal

WebhookServiceEventDataReason = Literal['carrier', 'customerRequest', 'fraud', 'nonPayment', 'scam', 'staff']

WEBHOOK_SERVICE_EVENT_DATA_REASON_VALUES: set[WebhookServiceEventDataReason] = { 'carrier', 'customerRequest', 'fraud', 'nonPayment', 'scam', 'staff',  }

def check_webhook_service_event_data_reason(value: str) -> WebhookServiceEventDataReason:
    if value in WEBHOOK_SERVICE_EVENT_DATA_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_EVENT_DATA_REASON_VALUES!r}")
