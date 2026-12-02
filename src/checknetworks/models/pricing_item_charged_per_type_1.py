from typing import Literal

PricingItemChargedPerType1 = Literal['channel', 'number', 'seat', 'service']

PRICING_ITEM_CHARGED_PER_TYPE_1_VALUES: set[PricingItemChargedPerType1] = { 'channel', 'number', 'seat', 'service',  }

def check_pricing_item_charged_per_type_1(value: str) -> PricingItemChargedPerType1:
    if value in PRICING_ITEM_CHARGED_PER_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRICING_ITEM_CHARGED_PER_TYPE_1_VALUES!r}")
