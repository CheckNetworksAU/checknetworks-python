from typing import Literal

SuspensionTakesEffectType3Type1 = Literal['cannot be suspended yet', 'within 1 business day', 'within 15 minutes']

SUSPENSION_TAKES_EFFECT_TYPE_3_TYPE_1_VALUES: set[SuspensionTakesEffectType3Type1] = { 'cannot be suspended yet', 'within 1 business day', 'within 15 minutes',  }

def check_suspension_takes_effect_type_3_type_1(value: str) -> SuspensionTakesEffectType3Type1:
    if value in SUSPENSION_TAKES_EFFECT_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUSPENSION_TAKES_EFFECT_TYPE_3_TYPE_1_VALUES!r}")
