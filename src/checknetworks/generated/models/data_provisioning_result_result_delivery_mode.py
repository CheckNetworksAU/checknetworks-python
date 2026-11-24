from typing import Literal

DataProvisioningResultResultDeliveryMode = Literal['l2', 'l3']

DATA_PROVISIONING_RESULT_RESULT_DELIVERY_MODE_VALUES: set[DataProvisioningResultResultDeliveryMode] = { 'l2', 'l3',  }

def check_data_provisioning_result_result_delivery_mode(value: str) -> DataProvisioningResultResultDeliveryMode:
    if value in DATA_PROVISIONING_RESULT_RESULT_DELIVERY_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROVISIONING_RESULT_RESULT_DELIVERY_MODE_VALUES!r}")
