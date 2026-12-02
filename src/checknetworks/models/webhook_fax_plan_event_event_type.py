from typing import Literal

WebhookFaxPlanEventEventType = Literal['fax.planClosed', 'fax.planOpened']

WEBHOOK_FAX_PLAN_EVENT_EVENT_TYPE_VALUES: set[WebhookFaxPlanEventEventType] = { 'fax.planClosed', 'fax.planOpened',  }

def check_webhook_fax_plan_event_event_type(value: str) -> WebhookFaxPlanEventEventType:
    if value in WEBHOOK_FAX_PLAN_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_FAX_PLAN_EVENT_EVENT_TYPE_VALUES!r}")
