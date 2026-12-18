from typing import Literal

WebhookServiceHandoffEventDataPathStatus = Literal['cut', 'live', 'noDeviceSeen', 'pathFailed', 'waitingForPath', 'waitingForWholesaler']

WEBHOOK_SERVICE_HANDOFF_EVENT_DATA_PATH_STATUS_VALUES: set[WebhookServiceHandoffEventDataPathStatus] = { 'cut', 'live', 'noDeviceSeen', 'pathFailed', 'waitingForPath', 'waitingForWholesaler',  }

def check_webhook_service_handoff_event_data_path_status(value: str) -> WebhookServiceHandoffEventDataPathStatus:
    if value in WEBHOOK_SERVICE_HANDOFF_EVENT_DATA_PATH_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SERVICE_HANDOFF_EVENT_DATA_PATH_STATUS_VALUES!r}")
