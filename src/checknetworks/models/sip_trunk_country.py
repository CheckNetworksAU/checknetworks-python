from typing import Literal

SipTrunkCountry = Literal['AU', 'NZ']

SIP_TRUNK_COUNTRY_VALUES: set[SipTrunkCountry] = { 'AU', 'NZ',  }

def check_sip_trunk_country(value: str) -> SipTrunkCountry:
    if value in SIP_TRUNK_COUNTRY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_COUNTRY_VALUES!r}")
