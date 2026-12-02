from typing import Literal

PricingItemChargedPerType3Type1 = Literal['channel', 'number', 'seat', 'service']

PRICING_ITEM_CHARGED_PER_TYPE_3_TYPE_1_VALUES: set[PricingItemChargedPerType3Type1] = { 'channel', 'number', 'seat', 'service',  }

def check_pricing_item_charged_per_type_3_type_1(value: str) -> PricingItemChargedPerType3Type1:
    if value in PRICING_ITEM_CHARGED_PER_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRICING_ITEM_CHARGED_PER_TYPE_3_TYPE_1_VALUES!r}")
