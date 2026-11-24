from typing import Literal

OpticommProductSuspensionTakesEffect = Literal['cannot be suspended yet', 'within 1 business day', 'within 15 minutes']

OPTICOMM_PRODUCT_SUSPENSION_TAKES_EFFECT_VALUES: set[OpticommProductSuspensionTakesEffect] = { 'cannot be suspended yet', 'within 1 business day', 'within 15 minutes',  }

def check_opticomm_product_suspension_takes_effect(value: str) -> OpticommProductSuspensionTakesEffect:
    if value in OPTICOMM_PRODUCT_SUSPENSION_TAKES_EFFECT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_PRODUCT_SUSPENSION_TAKES_EFFECT_VALUES!r}")
