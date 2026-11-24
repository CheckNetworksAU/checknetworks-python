from typing import Literal

SipTrunkDefaultStateType3Type1 = Literal['ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA']

SIP_TRUNK_DEFAULT_STATE_TYPE_3_TYPE_1_VALUES: set[SipTrunkDefaultStateType3Type1] = { 'ACT', 'NSW', 'NT', 'QLD', 'SA', 'TAS', 'VIC', 'WA',  }

def check_sip_trunk_default_state_type_3_type_1(value: str) -> SipTrunkDefaultStateType3Type1:
    if value in SIP_TRUNK_DEFAULT_STATE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_DEFAULT_STATE_TYPE_3_TYPE_1_VALUES!r}")
