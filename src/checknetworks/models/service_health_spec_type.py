from typing import Literal

ServiceHealthSpecType = Literal['Fixed Wireless', 'FTTB', 'FTTC', 'FTTN', 'FTTP', 'HFC']

SERVICE_HEALTH_SPEC_TYPE_VALUES: set[ServiceHealthSpecType] = { 'Fixed Wireless', 'FTTB', 'FTTC', 'FTTN', 'FTTP', 'HFC',  }

def check_service_health_spec_type(value: str) -> ServiceHealthSpecType:
    if value in SERVICE_HEALTH_SPEC_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SERVICE_HEALTH_SPEC_TYPE_VALUES!r}")
