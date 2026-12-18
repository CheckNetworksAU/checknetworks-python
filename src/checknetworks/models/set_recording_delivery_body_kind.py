from typing import Literal

SetRecordingDeliveryBodyKind = Literal['s3', 'sftp']

SET_RECORDING_DELIVERY_BODY_KIND_VALUES: set[SetRecordingDeliveryBodyKind] = { 's3', 'sftp',  }

def check_set_recording_delivery_body_kind(value: str) -> SetRecordingDeliveryBodyKind:
    if value in SET_RECORDING_DELIVERY_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SET_RECORDING_DELIVERY_BODY_KIND_VALUES!r}")
