from typing import Literal

DataServiceDetailHandoffType0PathStatus = Literal['cut', 'live', 'noDeviceSeen', 'pathFailed', 'waitingForPath', 'waitingForWholesaler']

DATA_SERVICE_DETAIL_HANDOFF_TYPE_0_PATH_STATUS_VALUES: set[DataServiceDetailHandoffType0PathStatus] = { 'cut', 'live', 'noDeviceSeen', 'pathFailed', 'waitingForPath', 'waitingForWholesaler',  }

def check_data_service_detail_handoff_type_0_path_status(value: str) -> DataServiceDetailHandoffType0PathStatus:
    if value in DATA_SERVICE_DETAIL_HANDOFF_TYPE_0_PATH_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_DETAIL_HANDOFF_TYPE_0_PATH_STATUS_VALUES!r}")
