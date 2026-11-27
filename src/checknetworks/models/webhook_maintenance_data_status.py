from typing import Literal

WebhookMaintenanceDataStatus = Literal['cancelled', 'completed', 'in_progress', 'scheduled']

WEBHOOK_MAINTENANCE_DATA_STATUS_VALUES: set[WebhookMaintenanceDataStatus] = { 'cancelled', 'completed', 'in_progress', 'scheduled',  }

def check_webhook_maintenance_data_status(value: str) -> WebhookMaintenanceDataStatus:
    if value in WEBHOOK_MAINTENANCE_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_MAINTENANCE_DATA_STATUS_VALUES!r}")
