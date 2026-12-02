from typing import Literal

TransitBgpSessionExportPolicyType2Type1 = Literal['default', 'full', 'partial']

TRANSIT_BGP_SESSION_EXPORT_POLICY_TYPE_2_TYPE_1_VALUES: set[TransitBgpSessionExportPolicyType2Type1] = { 'default', 'full', 'partial',  }

def check_transit_bgp_session_export_policy_type_2_type_1(value: str) -> TransitBgpSessionExportPolicyType2Type1:
    if value in TRANSIT_BGP_SESSION_EXPORT_POLICY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_BGP_SESSION_EXPORT_POLICY_TYPE_2_TYPE_1_VALUES!r}")
