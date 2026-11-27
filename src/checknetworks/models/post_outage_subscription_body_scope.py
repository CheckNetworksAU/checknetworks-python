from typing import Literal

PostOutageSubscriptionBodyScope = Literal['all', 'data', 'mobile', 'voice']

POST_OUTAGE_SUBSCRIPTION_BODY_SCOPE_VALUES: set[PostOutageSubscriptionBodyScope] = { 'all', 'data', 'mobile', 'voice',  }

def check_post_outage_subscription_body_scope(value: str) -> PostOutageSubscriptionBodyScope:
    if value in POST_OUTAGE_SUBSCRIPTION_BODY_SCOPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_OUTAGE_SUBSCRIPTION_BODY_SCOPE_VALUES!r}")
