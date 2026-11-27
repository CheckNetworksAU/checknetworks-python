from typing import Literal

ColocationSellUnit = Literal['full', 'half', 'ru', 'ru10', 'ru2', 'ru4']

COLOCATION_SELL_UNIT_VALUES: set[ColocationSellUnit] = { 'full', 'half', 'ru', 'ru10', 'ru2', 'ru4',  }

def check_colocation_sell_unit(value: str) -> ColocationSellUnit:
    if value in COLOCATION_SELL_UNIT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COLOCATION_SELL_UNIT_VALUES!r}")
