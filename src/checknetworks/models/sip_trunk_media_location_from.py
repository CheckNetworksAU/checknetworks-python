from typing import Literal

SipTrunkMediaLocationFrom = Literal['caller', 'trunk']

SIP_TRUNK_MEDIA_LOCATION_FROM_VALUES: set[SipTrunkMediaLocationFrom] = { 'caller', 'trunk',  }

def check_sip_trunk_media_location_from(value: str) -> SipTrunkMediaLocationFrom:
    if value in SIP_TRUNK_MEDIA_LOCATION_FROM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_MEDIA_LOCATION_FROM_VALUES!r}")
