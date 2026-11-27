from typing import Literal

DataProvisioningRecordDeliveryMode = Literal['l2', 'l3']

DATA_PROVISIONING_RECORD_DELIVERY_MODE_VALUES: set[DataProvisioningRecordDeliveryMode] = { 'l2', 'l3',  }

def check_data_provisioning_record_delivery_mode(value: str) -> DataProvisioningRecordDeliveryMode:
    if value in DATA_PROVISIONING_RECORD_DELIVERY_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROVISIONING_RECORD_DELIVERY_MODE_VALUES!r}")
