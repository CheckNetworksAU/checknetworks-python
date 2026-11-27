from typing import Literal

WebhookTrunkPlanChangeEventEventType = Literal['trunk.planChangeCancelled', 'trunk.planChanged', 'trunk.planChangeScheduled']

WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_EVENT_TYPE_VALUES: set[WebhookTrunkPlanChangeEventEventType] = { 'trunk.planChangeCancelled', 'trunk.planChanged', 'trunk.planChangeScheduled',  }

def check_webhook_trunk_plan_change_event_event_type(value: str) -> WebhookTrunkPlanChangeEventEventType:
    if value in WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_TRUNK_PLAN_CHANGE_EVENT_EVENT_TYPE_VALUES!r}")
