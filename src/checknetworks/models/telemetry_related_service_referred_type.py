from typing import Literal

TelemetryRelatedServiceReferredType = Literal['AVC']

TELEMETRY_RELATED_SERVICE_REFERRED_TYPE_VALUES: set[TelemetryRelatedServiceReferredType] = { 'AVC',  }

def check_telemetry_related_service_referred_type(value: str) -> TelemetryRelatedServiceReferredType:
    if value in TELEMETRY_RELATED_SERVICE_REFERRED_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TELEMETRY_RELATED_SERVICE_REFERRED_TYPE_VALUES!r}")
