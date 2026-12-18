from typing import Literal

WebhookColocationVisitEventEventType = Literal['colocation.visit.approved', 'colocation.visit.declined', 'colocation.visit.requested', 'colocation.visit.withdrawn']

WEBHOOK_COLOCATION_VISIT_EVENT_EVENT_TYPE_VALUES: set[WebhookColocationVisitEventEventType] = { 'colocation.visit.approved', 'colocation.visit.declined', 'colocation.visit.requested', 'colocation.visit.withdrawn',  }

def check_webhook_colocation_visit_event_event_type(value: str) -> WebhookColocationVisitEventEventType:
    if value in WEBHOOK_COLOCATION_VISIT_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_COLOCATION_VISIT_EVENT_EVENT_TYPE_VALUES!r}")
