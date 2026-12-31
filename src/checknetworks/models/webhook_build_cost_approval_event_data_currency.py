from typing import Literal

WebhookBuildCostApprovalEventDataCurrency = Literal['AUD']

WEBHOOK_BUILD_COST_APPROVAL_EVENT_DATA_CURRENCY_VALUES: set[WebhookBuildCostApprovalEventDataCurrency] = { 'AUD',  }

def check_webhook_build_cost_approval_event_data_currency(value: str) -> WebhookBuildCostApprovalEventDataCurrency:
    if value in WEBHOOK_BUILD_COST_APPROVAL_EVENT_DATA_CURRENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_BUILD_COST_APPROVAL_EVENT_DATA_CURRENCY_VALUES!r}")
