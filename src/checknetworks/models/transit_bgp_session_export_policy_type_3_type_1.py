from typing import Literal

TransitBgpSessionExportPolicyType3Type1 = Literal['default', 'full', 'partial']

TRANSIT_BGP_SESSION_EXPORT_POLICY_TYPE_3_TYPE_1_VALUES: set[TransitBgpSessionExportPolicyType3Type1] = { 'default', 'full', 'partial',  }

def check_transit_bgp_session_export_policy_type_3_type_1(value: str) -> TransitBgpSessionExportPolicyType3Type1:
    if value in TRANSIT_BGP_SESSION_EXPORT_POLICY_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_BGP_SESSION_EXPORT_POLICY_TYPE_3_TYPE_1_VALUES!r}")
