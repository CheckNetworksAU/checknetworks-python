from typing import Literal

ChargeQuoteState = Literal['accepted', 'declined', 'offered', 'withdrawn']

CHARGE_QUOTE_STATE_VALUES: set[ChargeQuoteState] = { 'accepted', 'declined', 'offered', 'withdrawn',  }

def check_charge_quote_state(value: str) -> ChargeQuoteState:
    if value in CHARGE_QUOTE_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHARGE_QUOTE_STATE_VALUES!r}")
