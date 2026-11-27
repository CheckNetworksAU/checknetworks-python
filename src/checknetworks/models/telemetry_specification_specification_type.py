from typing import Literal

TelemetrySpecificationSpecificationType = Literal['Service Health Telemetry Template']

TELEMETRY_SPECIFICATION_SPECIFICATION_TYPE_VALUES: set[TelemetrySpecificationSpecificationType] = { 'Service Health Telemetry Template',  }

def check_telemetry_specification_specification_type(value: str) -> TelemetrySpecificationSpecificationType:
    if value in TELEMETRY_SPECIFICATION_SPECIFICATION_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TELEMETRY_SPECIFICATION_SPECIFICATION_TYPE_VALUES!r}")
