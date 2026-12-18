from typing import Literal

EntraMfaIntegrationStatus = Literal['active', 'closed', 'paused']

ENTRA_MFA_INTEGRATION_STATUS_VALUES: set[EntraMfaIntegrationStatus] = { 'active', 'closed', 'paused',  }

def check_entra_mfa_integration_status(value: str) -> EntraMfaIntegrationStatus:
    if value in ENTRA_MFA_INTEGRATION_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTRA_MFA_INTEGRATION_STATUS_VALUES!r}")
