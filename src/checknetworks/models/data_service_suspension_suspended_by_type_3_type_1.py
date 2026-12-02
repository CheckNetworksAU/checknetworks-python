from typing import Literal

DataServiceSuspensionSuspendedByType3Type1 = Literal['checkNetworks', 'you']

DATA_SERVICE_SUSPENSION_SUSPENDED_BY_TYPE_3_TYPE_1_VALUES: set[DataServiceSuspensionSuspendedByType3Type1] = { 'checkNetworks', 'you',  }

def check_data_service_suspension_suspended_by_type_3_type_1(value: str) -> DataServiceSuspensionSuspendedByType3Type1:
    if value in DATA_SERVICE_SUSPENSION_SUSPENDED_BY_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_SUSPENSION_SUSPENDED_BY_TYPE_3_TYPE_1_VALUES!r}")
