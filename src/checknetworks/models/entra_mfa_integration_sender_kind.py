from typing import Literal

EntraMfaIntegrationSenderKind = Literal['alpha', 'number', 'shared']

ENTRA_MFA_INTEGRATION_SENDER_KIND_VALUES: set[EntraMfaIntegrationSenderKind] = { 'alpha', 'number', 'shared',  }

def check_entra_mfa_integration_sender_kind(value: str) -> EntraMfaIntegrationSenderKind:
    if value in ENTRA_MFA_INTEGRATION_SENDER_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTRA_MFA_INTEGRATION_SENDER_KIND_VALUES!r}")
