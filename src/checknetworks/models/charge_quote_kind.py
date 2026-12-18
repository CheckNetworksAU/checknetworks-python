from typing import Literal

ChargeQuoteKind = Literal['extra', 'remote_hands']

CHARGE_QUOTE_KIND_VALUES: set[ChargeQuoteKind] = { 'extra', 'remote_hands',  }

def check_charge_quote_kind(value: str) -> ChargeQuoteKind:
    if value in CHARGE_QUOTE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHARGE_QUOTE_KIND_VALUES!r}")
