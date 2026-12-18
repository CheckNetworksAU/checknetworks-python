from typing import Literal

TransitBgpSessionLiveType0SessionsItemStateType3Type1 = Literal['Disabled', 'Down', 'Established']

TRANSIT_BGP_SESSION_LIVE_TYPE_0_SESSIONS_ITEM_STATE_TYPE_3_TYPE_1_VALUES: set[TransitBgpSessionLiveType0SessionsItemStateType3Type1] = { 'Disabled', 'Down', 'Established',  }

def check_transit_bgp_session_live_type_0_sessions_item_state_type_3_type_1(value: str) -> TransitBgpSessionLiveType0SessionsItemStateType3Type1:
    if value in TRANSIT_BGP_SESSION_LIVE_TYPE_0_SESSIONS_ITEM_STATE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_BGP_SESSION_LIVE_TYPE_0_SESSIONS_ITEM_STATE_TYPE_3_TYPE_1_VALUES!r}")
