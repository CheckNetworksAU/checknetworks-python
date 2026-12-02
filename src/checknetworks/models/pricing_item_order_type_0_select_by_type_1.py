from typing import Literal

PricingItemOrderType0SelectByType1 = Literal['qualification']

PRICING_ITEM_ORDER_TYPE_0_SELECT_BY_TYPE_1_VALUES: set[PricingItemOrderType0SelectByType1] = { 'qualification',  }

def check_pricing_item_order_type_0_select_by_type_1(value: str) -> PricingItemOrderType0SelectByType1:
    if value in PRICING_ITEM_ORDER_TYPE_0_SELECT_BY_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRICING_ITEM_ORDER_TYPE_0_SELECT_BY_TYPE_1_VALUES!r}")
