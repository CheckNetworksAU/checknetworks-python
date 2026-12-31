from typing import Literal

WebhookBuildCostApprovalEventEventType = Literal['order.buildCostApprovalRequired']

WEBHOOK_BUILD_COST_APPROVAL_EVENT_EVENT_TYPE_VALUES: set[WebhookBuildCostApprovalEventEventType] = { 'order.buildCostApprovalRequired',  }

def check_webhook_build_cost_approval_event_event_type(value: str) -> WebhookBuildCostApprovalEventEventType:
    if value in WEBHOOK_BUILD_COST_APPROVAL_EVENT_EVENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BUILD_COST_APPROVAL_EVENT_EVENT_TYPE_VALUES!r}")
