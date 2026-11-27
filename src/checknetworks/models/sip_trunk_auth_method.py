from typing import Literal

SipTrunkAuthMethod = Literal['both', 'ip_acl', 'registration']

SIP_TRUNK_AUTH_METHOD_VALUES: set[SipTrunkAuthMethod] = { 'both', 'ip_acl', 'registration',  }

def check_sip_trunk_auth_method(value: str) -> SipTrunkAuthMethod:
    if value in SIP_TRUNK_AUTH_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIP_TRUNK_AUTH_METHOD_VALUES!r}")
