from typing import Literal

TelemetryMeasurementPeriodUnit = Literal['Days', 'Hours']

TELEMETRY_MEASUREMENT_PERIOD_UNIT_VALUES: set[TelemetryMeasurementPeriodUnit] = { 'Days', 'Hours',  }

def check_telemetry_measurement_period_unit(value: str) -> TelemetryMeasurementPeriodUnit:
    if value in TELEMETRY_MEASUREMENT_PERIOD_UNIT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TELEMETRY_MEASUREMENT_PERIOD_UNIT_VALUES!r}")
