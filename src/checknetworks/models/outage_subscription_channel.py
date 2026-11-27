from typing import Literal

OutageSubscriptionChannel = Literal['email', 'sms']

OUTAGE_SUBSCRIPTION_CHANNEL_VALUES: set[OutageSubscriptionChannel] = { 'email', 'sms',  }

def check_outage_subscription_channel(value: str) -> OutageSubscriptionChannel:
    if value in OUTAGE_SUBSCRIPTION_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OUTAGE_SUBSCRIPTION_CHANNEL_VALUES!r}")
