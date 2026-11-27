from typing import Literal

OutageSubscriptionStatus = Literal['active', 'pending']

OUTAGE_SUBSCRIPTION_STATUS_VALUES: set[OutageSubscriptionStatus] = { 'active', 'pending',  }

def check_outage_subscription_status(value: str) -> OutageSubscriptionStatus:
    if value in OUTAGE_SUBSCRIPTION_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OUTAGE_SUBSCRIPTION_STATUS_VALUES!r}")
