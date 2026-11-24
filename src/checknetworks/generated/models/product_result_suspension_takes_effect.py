from typing import Literal

ProductResultSuspensionTakesEffect = Literal['cannot be suspended yet', 'within 1 business day', 'within 15 minutes']

PRODUCT_RESULT_SUSPENSION_TAKES_EFFECT_VALUES: set[ProductResultSuspensionTakesEffect] = { 'cannot be suspended yet', 'within 1 business day', 'within 15 minutes',  }

def check_product_result_suspension_takes_effect(value: str) -> ProductResultSuspensionTakesEffect:
    if value in PRODUCT_RESULT_SUSPENSION_TAKES_EFFECT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCT_RESULT_SUSPENSION_TAKES_EFFECT_VALUES!r}")
