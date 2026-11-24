from typing import Literal

DataProvisioningRecordProtocol = Literal['IPoE', 'PPPoE']

DATA_PROVISIONING_RECORD_PROTOCOL_VALUES: set[DataProvisioningRecordProtocol] = { 'IPoE', 'PPPoE',  }

def check_data_provisioning_record_protocol(value: str) -> DataProvisioningRecordProtocol:
    if value in DATA_PROVISIONING_RECORD_PROTOCOL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_PROVISIONING_RECORD_PROTOCOL_VALUES!r}")
