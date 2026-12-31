from typing import Literal

WebhookBuildCostApprovalEventDataOrderType = Literal['enterpriseEthernet']

WEBHOOK_BUILD_COST_APPROVAL_EVENT_DATA_ORDER_TYPE_VALUES: set[WebhookBuildCostApprovalEventDataOrderType] = { 'enterpriseEthernet',  }

def check_webhook_build_cost_approval_event_data_order_type(value: str) -> WebhookBuildCostApprovalEventDataOrderType:
    if value in WEBHOOK_BUILD_COST_APPROVAL_EVENT_DATA_ORDER_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BUILD_COST_APPROVAL_EVENT_DATA_ORDER_TYPE_VALUES!r}")
