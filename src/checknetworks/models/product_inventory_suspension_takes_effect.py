from typing import Literal

ProductInventorySuspensionTakesEffect = Literal['within 1 business day', 'within 15 minutes']

PRODUCT_INVENTORY_SUSPENSION_TAKES_EFFECT_VALUES: set[ProductInventorySuspensionTakesEffect] = { 'within 1 business day', 'within 15 minutes',  }

def check_product_inventory_suspension_takes_effect(value: str) -> ProductInventorySuspensionTakesEffect:
    if value in PRODUCT_INVENTORY_SUSPENSION_TAKES_EFFECT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_INVENTORY_SUSPENSION_TAKES_EFFECT_VALUES!r}")
