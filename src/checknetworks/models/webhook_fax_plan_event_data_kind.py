from typing import Literal

WebhookFaxPlanEventDataKind = Literal['bundle', 'service']

WEBHOOK_FAX_PLAN_EVENT_DATA_KIND_VALUES: set[WebhookFaxPlanEventDataKind] = { 'bundle', 'service',  }

def check_webhook_fax_plan_event_data_kind(value: str) -> WebhookFaxPlanEventDataKind:
    if value in WEBHOOK_FAX_PLAN_EVENT_DATA_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_FAX_PLAN_EVENT_DATA_KIND_VALUES!r}")
