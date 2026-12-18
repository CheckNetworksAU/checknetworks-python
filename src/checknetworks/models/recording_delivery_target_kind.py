from typing import Literal

RecordingDeliveryTargetKind = Literal['s3', 'sftp']

RECORDING_DELIVERY_TARGET_KIND_VALUES: set[RecordingDeliveryTargetKind] = { 's3', 'sftp',  }

def check_recording_delivery_target_kind(value: str) -> RecordingDeliveryTargetKind:
    if value in RECORDING_DELIVERY_TARGET_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORDING_DELIVERY_TARGET_KIND_VALUES!r}")
