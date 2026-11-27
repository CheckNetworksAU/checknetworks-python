from typing import Literal

SipTrunkCurrency = Literal['AUD']

SIP_TRUNK_CURRENCY_VALUES: set[SipTrunkCurrency] = { 'AUD',  }

def check_sip_trunk_currency(value: str) -> SipTrunkCurrency:
    if value in SIP_TRUNK_CURRENCY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_CURRENCY_VALUES!r}")
