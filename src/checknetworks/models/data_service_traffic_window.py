from typing import Literal

DataServiceTrafficWindow = Literal['24h', '30d', '7d']

DATA_SERVICE_TRAFFIC_WINDOW_VALUES: set[DataServiceTrafficWindow] = { '24h', '30d', '7d',  }

def check_data_service_traffic_window(value: str) -> DataServiceTrafficWindow:
    if value in DATA_SERVICE_TRAFFIC_WINDOW_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_TRAFFIC_WINDOW_VALUES!r}")
