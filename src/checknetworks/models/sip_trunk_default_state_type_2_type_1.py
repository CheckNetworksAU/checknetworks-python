from typing import Literal

SipTrunkDefaultStateType2Type1 = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

SIP_TRUNK_DEFAULT_STATE_TYPE_2_TYPE_1_VALUES: set[SipTrunkDefaultStateType2Type1] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_sip_trunk_default_state_type_2_type_1(value: str) -> SipTrunkDefaultStateType2Type1:
    if value in SIP_TRUNK_DEFAULT_STATE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_DEFAULT_STATE_TYPE_2_TYPE_1_VALUES!r}")
