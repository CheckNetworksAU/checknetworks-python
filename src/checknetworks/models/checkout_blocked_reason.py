from typing import Literal

CheckoutBlockedReason = Literal['incomplete', 'needs_appointment', 'price_changed', 'qualification_expired', 'refused_by_rules']

CHECKOUT_BLOCKED_REASON_VALUES: set[CheckoutBlockedReason] = { 'incomplete', 'needs_appointment', 'price_changed', 'qualification_expired', 'refused_by_rules',  }

def check_checkout_blocked_reason(value: str) -> CheckoutBlockedReason:
    if value in CHECKOUT_BLOCKED_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHECKOUT_BLOCKED_REASON_VALUES!r}")
