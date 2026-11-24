from typing import Literal

DataProvisioningResultResultProtocol = Literal['IPoE', 'PPPoE']

DATA_PROVISIONING_RESULT_RESULT_PROTOCOL_VALUES: set[DataProvisioningResultResultProtocol] = { 'IPoE', 'PPPoE',  }

def check_data_provisioning_result_result_protocol(value: str) -> DataProvisioningResultResultProtocol:
    if value in DATA_PROVISIONING_RESULT_RESULT_PROTOCOL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROVISIONING_RESULT_RESULT_PROTOCOL_VALUES!r}")
