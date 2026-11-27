from typing import Literal

WebhookEndUserSpendEventDataTier = Literal[50, 85, 100]

WEBHOOK_END_USER_SPEND_EVENT_DATA_TIER_VALUES: set[WebhookEndUserSpendEventDataTier] = { 50, 85, 100,  }

def check_webhook_end_user_spend_event_data_tier(value: int) -> WebhookEndUserSpendEventDataTier:
    if value in WEBHOOK_END_USER_SPEND_EVENT_DATA_TIER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_END_USER_SPEND_EVENT_DATA_TIER_VALUES!r}")
