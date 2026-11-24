from typing import Literal

SuspensionTakesEffectType2Type1 = Literal['cannot be suspended yet', 'within 1 business day', 'within 15 minutes']

SUSPENSION_TAKES_EFFECT_TYPE_2_TYPE_1_VALUES: set[SuspensionTakesEffectType2Type1] = { 'cannot be suspended yet', 'within 1 business day', 'within 15 minutes',  }

def check_suspension_takes_effect_type_2_type_1(value: str) -> SuspensionTakesEffectType2Type1:
    if value in SUSPENSION_TAKES_EFFECT_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUSPENSION_TAKES_EFFECT_TYPE_2_TYPE_1_VALUES!r}")
