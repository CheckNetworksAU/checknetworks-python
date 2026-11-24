from typing import Literal

OutageSubscriptionScope = Literal['all', 'data', 'mobile', 'voice']

OUTAGE_SUBSCRIPTION_SCOPE_VALUES: set[OutageSubscriptionScope] = { 'all', 'data', 'mobile', 'voice',  }

def check_outage_subscription_scope(value: str) -> OutageSubscriptionScope:
    if value in OUTAGE_SUBSCRIPTION_SCOPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OUTAGE_SUBSCRIPTION_SCOPE_VALUES!r}")
