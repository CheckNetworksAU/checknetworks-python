from typing import Literal

GetDataServiceTrafficWindow = Literal['24h', '30d', '7d']

GET_DATA_SERVICE_TRAFFIC_WINDOW_VALUES: set[GetDataServiceTrafficWindow] = { '24h', '30d', '7d',  }

def check_get_data_service_traffic_window(value: str) -> GetDataServiceTrafficWindow:
    if value in GET_DATA_SERVICE_TRAFFIC_WINDOW_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICE_TRAFFIC_WINDOW_VALUES!r}")
