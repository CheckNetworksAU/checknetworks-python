from typing import Literal

DataServiceSuspensionSuspendedByType2Type1 = Literal['checkNetworks', 'you']

DATA_SERVICE_SUSPENSION_SUSPENDED_BY_TYPE_2_TYPE_1_VALUES: set[DataServiceSuspensionSuspendedByType2Type1] = { 'checkNetworks', 'you',  }

def check_data_service_suspension_suspended_by_type_2_type_1(value: str) -> DataServiceSuspensionSuspendedByType2Type1:
    if value in DATA_SERVICE_SUSPENSION_SUSPENDED_BY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_SUSPENSION_SUSPENDED_BY_TYPE_2_TYPE_1_VALUES!r}")
