from typing import Literal

PostOutageSubscriptionBodyChannel = Literal['email', 'sms']

POST_OUTAGE_SUBSCRIPTION_BODY_CHANNEL_VALUES: set[PostOutageSubscriptionBodyChannel] = { 'email', 'sms',  }

def check_post_outage_subscription_body_channel(value: str) -> PostOutageSubscriptionBodyChannel:
    if value in POST_OUTAGE_SUBSCRIPTION_BODY_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OUTAGE_SUBSCRIPTION_BODY_CHANNEL_VALUES!r}")
