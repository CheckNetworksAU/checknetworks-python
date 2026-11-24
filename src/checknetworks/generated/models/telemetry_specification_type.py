from typing import Literal

TelemetrySpecificationType = Literal['Fixed Wireless', 'FTTB', 'FTTC', 'FTTN', 'FTTP', 'HFC']

TELEMETRY_SPECIFICATION_TYPE_VALUES: set[TelemetrySpecificationType] = { 'Fixed Wireless', 'FTTB', 'FTTC', 'FTTN', 'FTTP', 'HFC',  }

def check_telemetry_specification_type(value: str) -> TelemetrySpecificationType:
    if value in TELEMETRY_SPECIFICATION_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TELEMETRY_SPECIFICATION_TYPE_VALUES!r}")
