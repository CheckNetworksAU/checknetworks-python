from typing import Literal

RecordingDeliveryTargetStatus = Literal['failing', 'new', 'ok']

RECORDING_DELIVERY_TARGET_STATUS_VALUES: set[RecordingDeliveryTargetStatus] = { 'failing', 'new', 'ok',  }

def check_recording_delivery_target_status(value: str) -> RecordingDeliveryTargetStatus:
    if value in RECORDING_DELIVERY_TARGET_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORDING_DELIVERY_TARGET_STATUS_VALUES!r}")
