from typing import Literal

WebhookFaxPlanEventDataStatus = Literal['closed', 'open']

WEBHOOK_FAX_PLAN_EVENT_DATA_STATUS_VALUES: set[WebhookFaxPlanEventDataStatus] = { 'closed', 'open',  }

def check_webhook_fax_plan_event_data_status(value: str) -> WebhookFaxPlanEventDataStatus:
    if value in WEBHOOK_FAX_PLAN_EVENT_DATA_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_FAX_PLAN_EVENT_DATA_STATUS_VALUES!r}")
