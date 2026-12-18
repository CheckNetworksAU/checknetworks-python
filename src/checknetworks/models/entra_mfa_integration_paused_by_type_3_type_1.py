from typing import Literal

EntraMfaIntegrationPausedByType3Type1 = Literal['customer', 'staff']

ENTRA_MFA_INTEGRATION_PAUSED_BY_TYPE_3_TYPE_1_VALUES: set[EntraMfaIntegrationPausedByType3Type1] = { 'customer', 'staff',  }

def check_entra_mfa_integration_paused_by_type_3_type_1(value: str) -> EntraMfaIntegrationPausedByType3Type1:
    if value in ENTRA_MFA_INTEGRATION_PAUSED_BY_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTRA_MFA_INTEGRATION_PAUSED_BY_TYPE_3_TYPE_1_VALUES!r}")
