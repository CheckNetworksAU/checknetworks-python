from typing import Literal

PricingItemOrderType0SelectByType2Type1 = Literal['qualification']

PRICING_ITEM_ORDER_TYPE_0_SELECT_BY_TYPE_2_TYPE_1_VALUES: set[PricingItemOrderType0SelectByType2Type1] = { 'qualification',  }

def check_pricing_item_order_type_0_select_by_type_2_type_1(value: str) -> PricingItemOrderType0SelectByType2Type1:
    if value in PRICING_ITEM_ORDER_TYPE_0_SELECT_BY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRICING_ITEM_ORDER_TYPE_0_SELECT_BY_TYPE_2_TYPE_1_VALUES!r}")
