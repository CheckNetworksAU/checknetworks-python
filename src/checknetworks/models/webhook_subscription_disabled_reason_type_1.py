from typing import Literal

WebhookSubscriptionDisabledReasonType1 = Literal['auto', 'manual']

WEBHOOK_SUBSCRIPTION_DISABLED_REASON_TYPE_1_VALUES: set[WebhookSubscriptionDisabledReasonType1] = { 'auto', 'manual',  }

def check_webhook_subscription_disabled_reason_type_1(value: str) -> WebhookSubscriptionDisabledReasonType1:
    if value in WEBHOOK_SUBSCRIPTION_DISABLED_REASON_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_SUBSCRIPTION_DISABLED_REASON_TYPE_1_VALUES!r}")
