from typing import Literal

PricingItemOrderType0Method = Literal['POST']

PRICING_ITEM_ORDER_TYPE_0_METHOD_VALUES: set[PricingItemOrderType0Method] = { 'POST',  }

def check_pricing_item_order_type_0_method(value: str) -> PricingItemOrderType0Method:
    if value in PRICING_ITEM_ORDER_TYPE_0_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRICING_ITEM_ORDER_TYPE_0_METHOD_VALUES!r}")
