from typing import Literal

SipTrunkConnectionDtmfMode = Literal['inband', 'rfc2833']

SIP_TRUNK_CONNECTION_DTMF_MODE_VALUES: set[SipTrunkConnectionDtmfMode] = { 'inband', 'rfc2833',  }

def check_sip_trunk_connection_dtmf_mode(value: str) -> SipTrunkConnectionDtmfMode:
    if value in SIP_TRUNK_CONNECTION_DTMF_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_CONNECTION_DTMF_MODE_VALUES!r}")
