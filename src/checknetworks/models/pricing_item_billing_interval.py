from typing import Literal

PricingItemBillingInterval = Literal['annual', 'monthly', 'once', 'per_message', 'per_minute', 'per_page', 'per_unit']

PRICING_ITEM_BILLING_INTERVAL_VALUES: set[PricingItemBillingInterval] = { 'annual', 'monthly', 'once', 'per_message', 'per_minute', 'per_page', 'per_unit',  }

def check_pricing_item_billing_interval(value: str) -> PricingItemBillingInterval:
    if value in PRICING_ITEM_BILLING_INTERVAL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRICING_ITEM_BILLING_INTERVAL_VALUES!r}")
